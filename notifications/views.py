from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.http import JsonResponse
from .models import Notification


@login_required
def notifications_view(request):
    notifs = Notification.objects.filter(user=request.user)
    # Mark all as read when the page is opened
    notifs.filter(is_read=False).update(is_read=True)
    return render(request, 'notifications/notifications.html', {
        'notifications': notifs,
    })


@login_required
@require_POST
def mark_all_read(request):
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return JsonResponse({'status': 'ok'})


@login_required
@require_POST
def delete_notification(request, pk):
    notif = get_object_or_404(Notification, pk=pk, user=request.user)
    notif.delete()
    return JsonResponse({'status': 'deleted'})
