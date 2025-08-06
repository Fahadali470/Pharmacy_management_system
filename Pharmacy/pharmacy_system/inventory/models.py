from django.db import models
from accounts.models import CustomerProfile

class Pharmacist(models.Model):
    name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    address = models.TextField()
    pay = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Employee(models.Model):
    name = models.CharField(max_length=100)
    mobile_no = models.CharField(max_length=15)
    address = models.TextField()
    pay = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return self.name

class Medicine(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    mfg_date = models.DateField()
    exp_date = models.DateField()

    def __str__(self):
        return self.name

class CartItem(models.Model):
    customer = models.ForeignKey(CustomerProfile, on_delete=models.CASCADE)
    medicine = models.ForeignKey(Medicine, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

    def __str__(self):
        return f"{self.quantity} x {self.medicine.name}"
    