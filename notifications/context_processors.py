# ══════════════════════════════════════════
# notifications/context_processors.py
# Makes unread_notifications_count available
# in EVERY template automatically.
# ══════════════════════════════════════════

from .models import Notification


def notifications_count(request):
    if request.user.is_authenticated:
        count = Notification.objects.filter(
            user=request.user, is_read=False
        ).count()
        return {'unread_notifications_count': count}
    return {'unread_notifications_count': 0}


# ══════════════════════════════════════════
# ADD THIS to config/settings.py
# inside TEMPLATES[0]['OPTIONS']['context_processors']:
# ══════════════════════════════════════════

# 'notifications.context_processors.notifications_count',

# Final context_processors list should look like:
# 'context_processors': [
#     'django.template.context_processors.debug',
#     'django.template.context_processors.request',
#     'django.contrib.auth.context_processors.auth',
#     'django.contrib.messages.context_processors.messages',
#     'notifications.context_processors.notifications_count',  # ← ADD THIS
# ],