from django.db import models
from django.contrib.auth.models import User

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    CATEGORY_CHOICES = [
        ('PR', 'Praca'),
        ('OS', 'Osobiste'),
        ('IN', 'Inne'),
    ]
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES, default='IN')

    def __str__(self):
        return self.title