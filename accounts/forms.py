# accounts/forms.py

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Profile


# ── Signup ────────────────────────────────────────────────────
class SignupForm(UserCreationForm):
    """
    Extends Django's built-in UserCreationForm.
    Adds: email, first/last name, and user_type selection.
    """
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name  = forms.CharField(max_length=50, required=True)
    user_type  = forms.ChoiceField(
        choices=Profile.USER_TYPE_CHOICES,
        widget=forms.RadioSelect,
        initial='worker',
    )

    class Meta:
        model  = User
        fields = ['username', 'first_name', 'last_name',
                  'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add 'form-control' CSS class to every field for uniform styling
        for field_name, field in self.fields.items():
            if field_name != 'user_type':
                field.widget.attrs.update({'class': 'form-control'})
        self.fields['username'].help_text = None
        self.fields['password1'].help_text = None
        self.fields['password2'].help_text = None

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email      = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name  = self.cleaned_data['last_name']
        if commit:
            user.save()
            # Set user_type on the auto-created profile
            user.profile.user_type = self.cleaned_data['user_type']
            user.profile.save()
        return user


# ── Login ─────────────────────────────────────────────────────
class LoginForm(AuthenticationForm):
    """Thin wrapper so we can inject CSS classes."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


# ── Edit User (basic info) ────────────────────────────────────
class UserUpdateForm(forms.ModelForm):
    email = forms.EmailField(required=True)

    class Meta:
        model  = User
        fields = ['first_name', 'last_name', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


# ── Edit Profile ──────────────────────────────────────────────
class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model  = Profile
        fields = ['image', 'phone', 'location', 'bio', 'skills', 'experience']
        widgets = {
            'bio': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 4,
                'placeholder': 'Tell employers about yourself...'
            }),
            'skills': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Driving, Cleaning, Baby care'
            }),
            'experience': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 3 years, Fresher'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+91 98765 43210'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Bengaluru, Karnataka'
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['image'].widget.attrs.update({'class': 'form-control', 'accept': 'image/*'})