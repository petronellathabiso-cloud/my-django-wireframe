# feedback/forms.py
from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ['issue_description', 'location', 'contact_info']
        widgets = {
            'issue_description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Describe the issue...'}),
            'location': forms.TextInput(attrs={'placeholder': 'Location'}),
            'contact_info': forms.TextInput(attrs={'placeholder': 'Optional contact info'}),
        }