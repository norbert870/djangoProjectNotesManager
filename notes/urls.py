from django.urls import path
from .views import note_list, register, edit_note, delete_note

urlpatterns = [
    path('', note_list, name='notes'),
    path('register/', register, name='register'),
    path('edit/<int:note_id>/', edit_note, name='edit_note'),
    path('delete/<int:note_id>/', delete_note, name='delete_note'),
]