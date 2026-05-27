from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Appointment

class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

class AppointmentForm(forms.ModelForm):
    consultation_charges = forms.IntegerField(disabled=True)

    class Meta:
        model = Appointment
        fields = ['doctorname', 'treatment', 'date', 'time_slot', 'consultation_charges']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }