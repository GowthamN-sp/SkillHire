from django.db import models

# Create your models here.
# accounts/models.py

from django.db import models
from django.contrib.auth.models import User


class Profile(models.Model):

    USER_TYPE_CHOICES = [
        ('worker',   'Worker'),
        ('employer', 'Employer'),
    ]

    user       = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    user_type  = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='worker')
    image      = models.ImageField(upload_to='profile_images/', null=True, blank=True)
    phone      = models.CharField(max_length=15, blank=True)
    location   = models.CharField(max_length=200, blank=True)
    bio        = models.TextField(blank=True)
    skills     = models.CharField(max_length=300, blank=True,
                                   help_text="Comma-separated. e.g. Driving, Cleaning")
    experience = models.CharField(max_length=100, blank=True,
                                   help_text="e.g. 3 years, Fresher")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} ({self.get_user_type_display()})"

    def get_skills_list(self):
        """Returns skills as a Python list."""
        return [s.strip() for s in self.skills.split(',') if s.strip()]

    class Meta:
        verbose_name = 'Profile'
        verbose_name_plural = 'Profiles'