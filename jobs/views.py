from django.shortcuts import render
# jobs/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.db.models import Q

from .models import Job, Application
from .forms import JobForm, ApplicationForm
from notifications.models import Notification


# ── Home / Job Listing ────────────────────────────────────────
def home(request):
    jobs = Job.objects.select_related('user').all()

    # Search
    query    = request.GET.get('q', '').strip()
    location = request.GET.get('location', '').strip()
    category = request.GET.get('category', '').strip()
    salary_min = request.GET.get('salary_min', '').strip()
    salary_max = request.GET.get('salary_max', '').strip()

    if query:
        jobs = jobs.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
    if location:
        jobs = jobs.filter(location__icontains=location)
    if category:
        jobs = jobs.filter(category=category)
    if salary_min.isdigit():
        jobs = jobs.filter(salary__gte=int(salary_min))
    if salary_max.isdigit():
        jobs = jobs.filter(salary__lte=int(salary_max))

    # Pagination — 9 cards per page
    paginator = Paginator(jobs, 9)
    page      = request.GET.get('page', 1)
    jobs_page = paginator.get_page(page)

    # Which jobs has this user already applied to?
    applied_ids = set()
    if request.user.is_authenticated:
        applied_ids = set(
            Application.objects.filter(applicant=request.user)
            .values_list('job_id', flat=True)
        )

    return render(request, 'jobs/home.html', {
        'jobs':         jobs_page,
        'categories':   Job.CATEGORY_CHOICES,
        'applied_ids':  applied_ids,
        'query':        query,
        'location':     location,
        'category':     category,
        'salary_min':   salary_min,
        'salary_max':   salary_max,
    })


# ── Job Detail ────────────────────────────────────────────────
def job_detail(request, pk):
    job = get_object_or_404(Job.objects.select_related('user', 'user__profile'), pk=pk)

    user_application = None
    if request.user.is_authenticated:
        user_application = Application.objects.filter(
            job=job, applicant=request.user
        ).first()

    return render(request, 'jobs/job_detail.html', {
        'job':              job,
        'user_application': user_application,
        'application_form': ApplicationForm(),
        'applicant_count':  job.get_applicant_count(),
    })


# ── Apply to Job ──────────────────────────────────────────────
@login_required
@require_POST
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    # Employers cannot apply
    if request.user.profile.user_type == 'employer':
        messages.error(request, "Employers cannot apply to jobs.")
        return redirect('job_detail', pk=pk)

    # Prevent applying to own job (edge case)
    if job.user == request.user:
        messages.error(request, "You cannot apply to your own job listing.")
        return redirect('job_detail', pk=pk)

    # Duplicate check
    if Application.objects.filter(job=job, applicant=request.user).exists():
        messages.warning(request, "You have already applied to this job.")
        return redirect('job_detail', pk=pk)

    form = ApplicationForm(request.POST)
    if form.is_valid():
        application = form.save(commit=False)
        application.job       = job
        application.applicant = request.user
        application.save()

        # Notify the employer
        Notification.objects.create(
            user=job.user,
            message=f"{request.user.get_full_name() or request.user.username} applied to your job: '{job.title}'.",
            link=f"/jobs/{job.pk}/applicants/",
        )

        messages.success(request, f"Applied to '{job.title}' successfully! ✅")
    else:
        messages.error(request, "Something went wrong. Please try again.")

    return redirect('job_detail', pk=pk)


# ── Withdraw Application ──────────────────────────────────────
@login_required
@require_POST
def withdraw_application(request, pk):
    application = get_object_or_404(Application, pk=pk, applicant=request.user)
    job_pk = application.job.pk
    application.delete()
    messages.info(request, "Application withdrawn.")
    return redirect('applied_jobs')


# ── Applied Jobs (Worker's view) ──────────────────────────────
@login_required
def applied_jobs(request):
    if request.user.profile.user_type != 'worker':
        messages.error(request, "This page is for workers only.")
        return redirect('home')

    applications = Application.objects.filter(
        applicant=request.user
    ).select_related('job', 'job__user').order_by('-applied_at')

    return render(request, 'jobs/applied_jobs.html', {
        'applications': applications,
    })


# ── Applicants Page (Employer's view) ─────────────────────────
@login_required
def applicants(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)

    status_filter = request.GET.get('status', '')
    apps = job.applications.select_related(
        'applicant', 'applicant__profile'
    ).all()

    if status_filter in ('pending', 'accepted', 'rejected'):
        apps = apps.filter(status=status_filter)

    return render(request, 'jobs/applicants.html', {
        'job':           job,
        'applications':  apps,
        'status_filter': status_filter,
        'counts': {
            'all':      job.applications.count(),
            'pending':  job.applications.filter(status='pending').count(),
            'accepted': job.applications.filter(status='accepted').count(),
            'rejected': job.applications.filter(status='rejected').count(),
        }
    })


# ── Update Application Status (Employer action) ───────────────
@login_required
@require_POST
def update_application_status(request, app_id):
    application = get_object_or_404(
        Application, pk=app_id, job__user=request.user
    )
    new_status = request.POST.get('status')

    if new_status in ('pending', 'accepted', 'rejected'):
        old_status = application.status
        application.status = new_status
        application.save()

        # Notify the worker only if status actually changed
        if old_status != new_status:
            status_display = dict(Application.STATUS_CHOICES)[new_status]
            Notification.objects.create(
                user=application.applicant,
                message=f"Your application for '{application.job.title}' was {status_display.lower()}.",
                link="/jobs/applied/",
            )
        messages.success(request, f"Application marked as {new_status}.")
    else:
        messages.error(request, "Invalid status.")

    return redirect('applicants', pk=application.job.pk)


# ── Create Job ────────────────────────────────────────────────
@login_required
def create_job(request):
    if request.user.profile.user_type != 'employer':
        messages.error(request, "Only employers can post jobs.")
        return redirect('home')

    form = JobForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        job = form.save(commit=False)
        job.user = request.user
        job.save()
        messages.success(request, f"Job '{job.title}' posted successfully! 🎉")
        return redirect('my_jobs')

    return render(request, 'jobs/create_job.html', {'form': form})


# ── Edit Job ──────────────────────────────────────────────────
@login_required
def edit_job(request, pk):
    job  = get_object_or_404(Job, pk=pk, user=request.user)
    form = JobForm(request.POST or None, request.FILES or None, instance=job)

    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, "Job updated successfully! ✅")
        return redirect('my_jobs')

    return render(request, 'jobs/edit_job.html', {'form': form, 'job': job})


# ── Delete Job ────────────────────────────────────────────────
@login_required
@require_POST
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk, user=request.user)
    job.delete()
    messages.success(request, "Job deleted.")
    return redirect('my_jobs')


# ── My Jobs (Employer's listings) ────────────────────────────
@login_required
def my_jobs(request):
    if request.user.profile.user_type != 'employer':
        messages.error(request, "Only employers can access this page.")
        return redirect('home')

    jobs = Job.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'jobs/my_jobs.html', {'jobs': jobs})


# ── Save / Unsave Job (AJAX toggle) ──────────────────────────
@login_required
@require_POST
def toggle_save_job(request, pk):
    job = get_object_or_404(Job, pk=pk)
    if request.user in job.saved_by.all():
        job.saved_by.remove(request.user)
        saved = False
    else:
        job.saved_by.add(request.user)
        saved = True
    return JsonResponse({'saved': saved})


# ── Saved Jobs ────────────────────────────────────────────────
@login_required
def saved_jobs(request):
    jobs = request.user.saved_jobs.all().order_by('-created_at')
    return render(request, 'jobs/saved_jobs.html', {'jobs': jobs})


# ── Worker Dashboard ──────────────────────────────────────────
@login_required
def worker_dashboard(request):
    if request.user.profile.user_type != 'worker':
        messages.error(request, "This page is for workers only.")
        return redirect('home')

    # Calculate statistics
    total_applied = Application.objects.filter(applicant=request.user).count()
    total_accepted = Application.objects.filter(applicant=request.user, status='accepted').count()
    total_pending = Application.objects.filter(applicant=request.user, status='pending').count()
    total_rejected = Application.objects.filter(applicant=request.user, status='rejected').count()
    total_saved = request.user.saved_jobs.count()

    # Recent applications
    recent_apps = Application.objects.filter(
        applicant=request.user
    ).select_related('job').order_by('-applied_at')[:5]

    # Recommended jobs (simple logic: latest jobs not applied to)
    applied_job_ids = Application.objects.filter(applicant=request.user).values_list('job_id', flat=True)
    recommended_jobs = Job.objects.exclude(id__in=applied_job_ids).order_by('-created_at')[:5]

    # Chart data (last 14 days activity)
    from datetime import timedelta
    from django.utils import timezone
    today = timezone.now().date()
    last_14_days = [today - timedelta(days=i) for i in range(13, -1, -1)]
    
    chart_labels = [d.strftime('%m/%d') for d in last_14_days]
    chart_counts = []
    for day in last_14_days:
        count = Application.objects.filter(
            applicant=request.user,
            applied_at__date=day
        ).count()
        chart_counts.append(count)

    return render(request, 'jobs/worker_dashboard.html', {
        'total_applied': total_applied,
        'total_accepted': total_accepted,
        'total_pending': total_pending,
        'total_rejected': total_rejected,
        'total_saved': total_saved,
        'recent_apps': recent_apps,
        'recommended_jobs': recommended_jobs,
        'chart_data': {
            'labels': chart_labels,
            'counts': chart_counts,
        }
    })


# ── Employer Dashboard ────────────────────────────────────────
@login_required
def employer_dashboard(request):
    if request.user.profile.user_type != 'employer':
        messages.error(request, "This page is for employers only.")
        return redirect('home')

    # Calculate statistics
    total_jobs = Job.objects.filter(user=request.user).count()
    total_applicants = Application.objects.filter(job__user=request.user).count()
    total_pending = Application.objects.filter(job__user=request.user, status='pending').count()
    total_accepted = Application.objects.filter(job__user=request.user, status='accepted').count()

    # Get jobs with application counts
    jobs = Job.objects.filter(user=request.user).prefetch_related('applications')
    jobs_with_counts = []
    for job in jobs:
        jobs_with_counts.append({
            'job': job,
            'total': job.applications.count(),
            'pending': job.applications.filter(status='pending').count(),
            'accepted': job.applications.filter(status='accepted').count(),
        })

    # Recent applicants
    recent_applicants = Application.objects.filter(
        job__user=request.user
    ).select_related('applicant', 'job').order_by('-applied_at')[:5]

    # Chart data (last 14 days)
    from datetime import timedelta
    from django.utils import timezone
    today = timezone.now().date()
    last_14_days = [today - timedelta(days=i) for i in range(13, -1, -1)]
    
    chart_labels = [d.strftime('%m/%d') for d in last_14_days]
    chart_counts = []
    for day in last_14_days:
        count = Application.objects.filter(
            job__user=request.user,
            applied_at__date=day
        ).count()
        chart_counts.append(count)

    return render(request, 'jobs/employer_dashboard.html', {
        'total_jobs': total_jobs,
        'total_applicants': total_applicants,
        'total_pending': total_pending,
        'total_accepted': total_accepted,
        'jobs_with_counts': jobs_with_counts,
        'recent_applicants': recent_applicants,
        'chart_data': {
            'labels': chart_labels,
            'counts': chart_counts,
        }
    })


# ── Error pages ───────────────────────────────────────────────
def error_404(request, exception):
    return render(request, 'errors/404.html', status=404)

def error_500(request):
    return render(request, 'errors/500.html', status=500)