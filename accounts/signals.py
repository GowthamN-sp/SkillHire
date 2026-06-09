# accounts/signals.py
# Automatically creates a Profile whenever a new User is registered.
# Django "signals" are like event listeners — post_save fires after a model is saved.

from django.db.models.signals import post_save
from django.contrib.auth.models import User
from django.dispatch import receiver
from .models import Profile


@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    """Fire when a NEW User is created → make a blank Profile for them."""
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_profile(sender, instance, **kwargs):
    """Fire every time a User is saved → keep the Profile in sync."""
    # Guard against missing profile (e.g. existing users before this feature)
    if hasattr(instance, 'profile'):
        instance.profile.save()
    else:
        Profile.objects.create(user=instance)