# jobs/forms.py

from django import forms
from .models import Job, Application


class JobForm(forms.ModelForm):
    """Used for both Create and Edit job."""
    class Meta:
        model  = Job
        fields = ['title', 'category', 'salary', 'location',
                  'phone', 'description', 'image']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. House Maid Required'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'salary': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'Monthly salary in ₹'
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. Koramangala, Bengaluru'
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+91 98765 43210'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe the job role, requirements, timings...'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),
        }


class ApplicationForm(forms.ModelForm):
    """Worker fills this when applying to a job."""
    class Meta:
        model  = Application
        fields = ['cover_note']
        widgets = {
            'cover_note': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Introduce yourself briefly — your experience, availability, why you\'re a good fit...'
            }),
        }
        labels = {
            'cover_note': 'Message to Employer (optional)'
        }