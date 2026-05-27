from django.shortcuts import render, get_object_or_404, redirect
from .models import AllDoctors, Treatments, Appointment
from .forms import AppointmentForm
from django.contrib.auth.decorators import login_required

from .forms import SignUpForm
from django.contrib.auth import login

from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_user(request):
    logout(request)
    return redirect('/accounts/login/')


# 🏠 Home Page
@login_required
def home(request):
    return render(request, 'home.html')


@login_required
# 👨‍⚕️ All Doctors Page
def all_doctors(request):
    doctors = AllDoctors.objects.all()
    return render(request, 'alldoctors.html', {'doctors': doctors})


@login_required
# 💊 Treatments List Page
def treatments_list(request):
    treatments = Treatments.objects.all()
    return render(request, 'treatments.html', {'treatments': treatments})


# 📌 Entry point (login required)
@login_required
def treatment_cards(request):
    treatments = Treatments.objects.all()
    return render(request, 'treatment_cards.html', {'treatments': treatments})


@login_required
# 👨‍⚕️ Doctors by Treatment
def doctors_by_treatment(request, treatment_id):
    treatment = get_object_or_404(Treatments, id=treatment_id)

    doctors = AllDoctors.objects.filter(
        specialization=treatment.category
    )

    return render(request, 'appointment.html', {
        'treatment': treatment,
        'doctors': doctors
    })


# 📅 Book Appointment (login required)
@login_required
def book_appointment(request, doctor_id, treatment_id):
    doctor = get_object_or_404(AllDoctors, id=doctor_id)
    treatment = get_object_or_404(Treatments, id=treatment_id)

    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.doctorname = doctor
            appointment.treatment = treatment
            appointment.save()
            return redirect('home')

    else:
        form = AppointmentForm()

    return render(request, 'appointmentform.html', {
        'form': form,
        'doctor': doctor,
        'treatment': treatment
    })



def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)

        if form.is_valid():
            user = form.save()

            login(request, user)  # auto login after signup
            return redirect('home')
    else:
        form = SignUpForm()

    return render(request, 'registration/signup.html', {'form': form})