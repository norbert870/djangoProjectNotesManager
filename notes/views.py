from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Note
from .forms import NoteForm
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import get_object_or_404

@login_required
def note_list(request):
    query = request.GET.get('q', '')
    notes = Note.objects.filter(user=request.user)
    if query:
        notes = notes.filter(title__icontains=query) | notes.filter(content__icontains=query)

    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            return redirect('notes')
    else:
        form = NoteForm()

    return render(request, 'notes/notes.html', {
        'notes': notes,
        'form': form,
        'query': query
    })
    
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('notes')
    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

@login_required
def edit_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)

    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect('notes')
    else:
        form = NoteForm(instance=note)

    return render(request, 'notes/edit_note.html', {'form': form})


@login_required
def delete_note(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)

    if request.method == 'POST':
        note.delete()
        return redirect('notes')

    return render(request, 'notes/delete_note.html', {'note': note})