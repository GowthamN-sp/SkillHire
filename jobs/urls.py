# jobs/urls.py

from django.urls import path
from . import views

urlpatterns = [
    # Public
    path('',                            views.home,                     name='home'),
    path('jobs/<int:pk>/',              views.job_detail,               name='job_detail'),

    # Worker actions
    path('jobs/<int:pk>/apply/',        views.apply_job,                name='apply_job'),
    path('jobs/applied/',               views.applied_jobs,             name='applied_jobs'),
    path('jobs/application/<int:pk>/withdraw/', views.withdraw_application, name='withdraw_application'),
    path('jobs/<int:pk>/save/',         views.toggle_save_job,          name='toggle_save_job'),
    path('jobs/saved/',                 views.saved_jobs,               name='saved_jobs'),

    # Dashboards
    path('dashboard/',                  views.worker_dashboard,         name='worker_dashboard'),
    path('dashboard/employer/',         views.employer_dashboard,       name='employer_dashboard'),

    # Employer actions
    path('jobs/create/',                views.create_job,               name='create_job'),
    path('jobs/<int:pk>/edit/',         views.edit_job,                 name='edit_job'),
    path('jobs/<int:pk>/delete/',       views.delete_job,               name='delete_job'),
    path('jobs/<int:pk>/applicants/',   views.applicants,               name='applicants'),
    path('jobs/application/<int:app_id>/status/', views.update_application_status, name='update_application_status'),
    path('jobs/mine/',                  views.my_jobs,                  name='my_jobs'),
]
