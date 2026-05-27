from django.db import models

SPECIALIZATIONS = [
    ('cardiology', 'Cardiology'),
    ('dermatology', 'Dermatology'),
    ('orthopedic', 'Orthopedic'),
    ('general', 'General Physician'),
]

TIME_SLOTS = [
    ('9-10', '9 AM - 10 AM'),
    ('10-11', '10 AM - 11 AM'),
    ('11-12', '11 AM - 12 PM'),
    ('2-3', '2 PM - 3 PM'),
    ('3-4', '3 PM - 4 PM'),
]

All_Lab_Tests = [
    ('CBC'),
    ('LFT'),
    ('urine total test'),
    ('urine microscopic'),
    ('Serum Routine'),
    ('Thyroid'),
]

test_result = [
    ('pemding'),
    ('ongoing'),
    ('completed'),
]

test_range = [
    ('Nil'),
    ('positive'),
    ('negative'),
    ('normal'),
    ('abnormal'),
]

All_Lab_Tests = [
    ('cbc', 'CBC'),
    ('lft', 'LFT'),
    ('urine_total', 'Urine Total Test'),
    ('urine_micro', 'Urine Microscopic'),
    ('serum', 'Serum Routine'),
    ('thyroid', 'Thyroid'),
]

test_result = [
    ('pending', 'Pending'),
    ('ongoing', 'Ongoing'),
    ('completed', 'Completed'),
]

test_range = [
    ('nil', 'Nil'),
    ('positive', 'Positive'),
    ('negative', 'Negative'),
    ('normal', 'Normal'),
    ('abnormal', 'Abnormal'),
]

class AllDoctors(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=50, choices=SPECIALIZATIONS)

    def __str__(self):
        return self.name


class Treatments(models.Model):
    treatment_name = models.CharField(max_length=100)
    category = models.CharField(max_length=50, choices=SPECIALIZATIONS)
    doctorname = models.ForeignKey(AllDoctors, on_delete=models.CASCADE)
    description = models.TextField()
    dos = models.TextField()       # ✅ Do's
    donts = models.TextField()     # ✅ Don'ts

    def __str__(self):
        return self.treatment_name


class Appointment(models.Model):
    doctorname = models.ForeignKey(AllDoctors, on_delete=models.CASCADE)
    treatment = models.ForeignKey(Treatments, on_delete=models.CASCADE)
    date = models.DateField()
    time_slot = models.CharField(max_length=20, choices=TIME_SLOTS)
    consultation_charges = models.IntegerField(default=550)

    def __str__(self):
        return f"{self.doctorname} - {self.date}"


# from django.db import models
from django.contrib.auth.models import User


class LabTech(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    emp_id = models.CharField(max_length=50)
    qualification = models.CharField(max_length=100)
    year_of_experience = models.IntegerField()

    def __str__(self):
        return self.user.username


class LabTest(models.Model):
    appointment = models.ForeignKey('Appointment', on_delete=models.CASCADE)
    referred_by = models.ForeignKey('AllDoctors', on_delete=models.CASCADE)

    patient_name = models.CharField(max_length=100)

    lab_test = models.CharField(max_length=50, choices=All_Lab_Tests)
    lab_result_status = models.CharField(max_length=20, choices=test_result, default='pending')

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} - {self.lab_test}"


class LabResult(models.Model):
    lab_test = models.OneToOneField(LabTest, on_delete=models.CASCADE)

    result_range = models.CharField(
        max_length=50,
        choices=test_range,
        default='normal'
    )
    result_desc = models.TextField()
    test_cost = models.IntegerField()

    def __str__(self):
        return f"Result for {self.lab_test}"