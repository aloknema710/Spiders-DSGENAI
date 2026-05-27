from django import forms
from doctors.models import Appointment

class AppointmentForm(forms.ModelForm):
    consultation_charge=forms.CharField(disabled=True, required=False)
    class Meta:
        model = Appointment
        fields = ['doctorname', 'category','date', 'time']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}), 
            'time': forms.TimeInput(attrs={'type': 'time'})  
        }
        