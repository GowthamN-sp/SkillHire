from django.shortcuts import render

# Create your views here.
# accounts/views.py

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import SignupForm, LoginForm, UserUpdateForm, ProfileUpdateForm
from .models import Profile


# ── Signup ────────────────────────────────────────────────────
def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = SignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, f"Welcome to SkillHire, {user.first_name}! 🎉")
        return redirect('home')

    return render(request, 'accounts/signup.html', {'form': form})


# ── Login ─────────────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = LoginForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.get_user()
        login(request, user)
        messages.success(request, f"Welcome back, {user.first_name or user.username}!")
        # Respect ?next= redirect
        next_url = request.GET.get('next', 'home')
        return redirect(next_url)

    return render(request, 'accounts/login.html', {'form': form})


# ── Logout ────────────────────────────────────────────────────
@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You've been logged out. See you soon!")
    return redirect('login')


# ── Public Profile ────────────────────────────────────────────
def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile      = profile_user.profile

    # Jobs posted by this user (if employer)
    posted_jobs = profile_user.job_set.all().order_by('-created_at')[:6] \
        if profile.user_type == 'employer' else None

    return render(request, 'accounts/profile.html', {
        'profile_user': profile_user,
        'profile':      profile,
        'posted_jobs':  posted_jobs,
    })


# ── Dashboard redirect ────────────────────────────────────────
@login_required
def dashboard_redirect(request):
    """Send users to the right dashboard based on their role."""
    if request.user.profile.user_type == 'employer':
        return redirect('employer_dashboard')
    return redirect('worker_dashboard')


# ── Edit Profile ──────────────────────────────────────────────
@login_required
def edit_profile_view(request):
    user_form    = UserUpdateForm(instance=request.user)
    profile_form = ProfileUpdateForm(instance=request.user.profile)

    if request.method == 'POST':
        user_form    = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(
            request.POST, request.FILES, instance=request.user.profile
        )
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Profile updated successfully! ✅")
            return redirect('profile', username=request.user.username)
        else:
            messages.error(request, "Please fix the errors below.")

    return render(request, 'accounts/edit_profile.html', {

        'user_form':    user_form,
        'profile_form': profile_form,
    })