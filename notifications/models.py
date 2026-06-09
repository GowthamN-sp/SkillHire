from django.db import models

# Create your models here.
# ══════════════════════════════════════════
# notifications/models.py
# ══════════════════════════════════════════
from django.db import models
from django.contrib.auth.models import User


class Notification(models.Model):
    user       = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    message    = models.CharField(max_length=300)
    link       = models.CharField(max_length=200, blank=True)
    is_read    = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"→ {self.user.username}: {self.message[:50]}"


