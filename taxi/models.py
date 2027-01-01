from django.db import models
from accounts.models import *
# Create your models here.

class Driver(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.user.username
    


class Car(models.Model):
    driver = models.OneToOneField(Driver, on_delete=models.CASCADE)
    model = models.CharField(max_length=150)
    number = models.CharField(max_length=50, unique=True)


class Tariff(models.Model):
    name = models.CharField(max_length=150)
    base_price = models.DecimalField(max_digits=15, decimal_places=2)
    price_per_km = models.DecimalField(max_digits=15, decimal_places=2)
    is_active = models.BooleanField(default=True)
    def __str__(self):
        return self.name
    