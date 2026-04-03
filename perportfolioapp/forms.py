from django import forms
from .models import *

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contacts
        fields = ['name','email','message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name'
            }),
            'email' : forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder' : 'Your Email'
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder' : 'Your Message',
                'rows': 4
            }),
        }