from django import forms
from .models import Skill, Hobby, PortfolioItem, ContactMessage

class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ['name', 'proficiency']


class HobbyForm(forms.ModelForm):
    class Meta:
        model = Hobby
        fields = ['name','icon']


class PortfolioForm(forms.ModelForm):
    class Meta:
        model = PortfolioItem
        fields = ['title', 'description', 'category', 'image','pdf']


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']

        widgets = {
        'name': forms.TextInput(attrs={
            'placeholder': 'First Name',
            'class': 'form-control'
        }),
        'email': forms.EmailInput(attrs={
            'placeholder': 'Email Address',
            'class': 'form-control'
        }),
        'message': forms.Textarea(attrs={
            'placeholder': 'Your Message',
            'class': 'form-control',
            'rows': 4
        }),
    }
    labels = {
        'name': '',
        'email': '',
        'message': '',
    }