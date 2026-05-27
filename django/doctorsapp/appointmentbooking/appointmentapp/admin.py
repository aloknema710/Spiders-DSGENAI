from django.contrib import admin
from .models import AllDoctors, Treatments, Appointment
# Register your models here.
@admin.register(AllDoctors)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'specialization')
    search_fields = ('name',)

@admin.register(Treatments)
class TreatmentAdmin(admin.ModelAdmin):
    list_display = ('treatment_name', 'category', 'doctorname')
    list_filter = ('category',)

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctorname', 'treatment', 'date', 'time_slot')
    list_filter = ('date', 'time_slot')