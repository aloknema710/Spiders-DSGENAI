from django.shortcuts import render,redirect
from doctors.models import Alldoctors,Alltreatments
from doctors.forms import AppointmentForm
# Create your views here.
def alldoc(request):
    doctors = Alldoctors.objects.all() 
    return render(request,'doctors/alldoctors.html', {"doctors": doctors})

def alltreatments(request):
    treatments = Alltreatments.objects.select_related('doctor_name').all()
    return render(request,'doctors/alltreatments.html', {'treatments': treatments})

def book_treatments(request):
    treatments = Alltreatments.objects.all()
    return render(request, "doctors/book_treatments.html", {
        'treatments': treatments
    })


def book_doctors(request, id):
    treatments = Alltreatments.objects.get(id=id)
    doctors = Alldoctors.objects.filter(alltreatments=treatments)

    return render(request, 'doctors/book_doctors.html', {
        'treatments': treatments,
        'doctors': doctors
    })






def appointmentform(request, id):
    doctor = Alldoctors.objects.get(id=id)

    if request.method == "POST":
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save(commit=False)  
            appointment.consultation_charge = 550  
            appointment.user = request.user 
            appointment.save()
            return redirect('appointmentform', id=id)

    else:
        form = AppointmentForm(initial={
            'doctorname': doctor.name,
            'category': doctor.specialized,
            'consultation_charge': 550
        })

    return render(request, 'doctors/appointmentform.html', {"form": form})