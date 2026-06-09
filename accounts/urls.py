# accounts/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('signup/',                     views.signup_view,        name='signup'),
    path('login/',                      views.login_view,         name='login'),
    path('logout/',                     views.logout_view,        name='logout'),
    path('dashboard/',                  views.dashboard_redirect, name='dashboard'),
    path('profile/edit/',               views.edit_profile_view,  name='edit_profile'),
    path('profile/<str:username>/',     views.profile_view,       name='profile'),
]