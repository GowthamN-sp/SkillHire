# config/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # Jobs app (your existing routes)
    path('', include('jobs.urls')),

    # Accounts app (login, signup, profile)
    path('accounts/', include('accounts.urls')),

    # Notifications app
    path('notifications/', include('notifications.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Custom error pages
handler404 = 'jobs.views.error_404'
handler500 = 'jobs.views.error_500'