from django.db import models

# Create your models here.
class Company(models.Model):
    Name=models.CharField(max_length=100)
    Ceo=models.CharField(max_length=100)
    Origin=models.CharField(max_length=100)
    ETBS_year=models.IntegerField()

    def __str__(self):
        return self.name

class Products(models.Model):
    Product_name = models.CharField(max_length=50)
    Model = models.CharField(max_length=50)
    Color = models.CharField(max_length=10)
    Price = models.PositiveIntegerField()
    Fuel = models.CharField(max_length=50)
    Seat_type = models.PositiveIntegerField(max_length=50)
    Company = models.ForeignKey(Company,on_delete=models.CASCADE)
    
    def __str__(self):
        return self.Product_name