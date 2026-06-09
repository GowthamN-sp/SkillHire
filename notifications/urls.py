from django.urls import path
from . import views

urlpatterns = [
    path('',                        views.notifications_view,  name='notifications'),
    path('mark-all-read/',          views.mark_all_read,       name='mark_all_read'),
    path('<int:pk>/delete/',        views.delete_notification, name='delete_notification'),
]