from django import forms
from .models import Student

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['name','email','course','age','college']


class UserRegistrationForm(UserCreationForm):
    email=forms.EmailField(required=True)
    class Meta:
        model=User
        fields=['username','email','password1','password2']


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Apply same class to ALL fields
        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control',
            })