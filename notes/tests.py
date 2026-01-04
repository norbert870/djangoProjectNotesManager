from django.test import TestCase
from django.contrib.auth.models import User
from .models import Note

class NoteTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.note = Note.objects.create(user=self.user, title='Test', content='Treść testowa')

    def test_note_creation(self):
        self.assertEqual(self.note.title, 'Test')
        self.assertEqual(str(self.note), 'Test')

    def test_note_list_view_requires_login(self):
        response = self.client.get('/')
        self.assertRedirects(response, '/login/?next=/')

    def test_note_list_view_authenticated(self):
        self.client.login(username='testuser', password='12345')
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test')
