from django import forms
from django.contrib.auth.forms import UserCreationForm
from core.models import CustomUser, Announcement


class CustomUserCreationForm(UserCreationForm):
    """
    Custom user registration form with Bootstrap styling.
    """
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'Username',
            'email': 'Email Address',
            'password1': 'Password',
            'password2': 'Confirm Password',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Apply Bootstrap classes and placeholders to each field
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control rounded-3 py-2',
                'placeholder': field.label
            })

        # Remove default Django help texts for cleaner UI
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''


# ✅ ANNOUNCEMENT FORM (fixed to use 'message' instead of 'content')
class AnnouncementForm(forms.ModelForm):
    """
    Form for creating and editing announcements.
    """
    class Meta:
        model = Announcement
        fields = ['title', 'message']
        labels = {
            'title': 'Announcement Title',
            'message': 'Details',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Apply Bootstrap styling
        self.fields['title'].widget.attrs.update({
            'class': 'form-control rounded-3 py-2',
            'placeholder': 'Enter announcement title'
        })

        self.fields['message'].widget.attrs.update({
            'class': 'form-control rounded-3 py-2',
            'placeholder': 'Write announcement details here...',
            'rows': 4
        })
