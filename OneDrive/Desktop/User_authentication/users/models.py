from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = [
        ('artist', 'Artist'),
        ('viewer', 'Viewer'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    approved = models.BooleanField(default=False)  # Staff controls this for artists

    def __str__(self):
        return f"{self.user.username} ({self.role}) - {'Approved' if self.approved else 'Pending'}"
