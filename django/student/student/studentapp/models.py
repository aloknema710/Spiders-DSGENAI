from django.db import models

# Create your models here.
class STUDENT(models.Model):
    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    degree = models.CharField(max_length=200)
    marks = models.IntegerField()
    grade = models.CharField(max_length=10)
    address = models.CharField(max_length=100)

    def __str__(self):
        return self.name