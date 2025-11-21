from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    User_types = (
        ('organiser', 'Organiser'),
        ('member', 'Member'),
    )
    username = models.CharField(max_length=128, unique=True)
    user_type = models.CharField(max_length=10, choices=User_types, default='organiser')
    first_name = models.CharField(max_length=40, blank=True)
    last_name = models.CharField(max_length=40, blank=True)


class Event(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=40, null=False)
    description = models.CharField(max_length=40, null=False)
    date = models.DateField(blank=True, null=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    organiser = models.ForeignKey(User, on_delete=models.CASCADE, default=False)

    def __str__(self):
        return self.name


class Ticket(models.Model):
    id = models.AutoField(primary_key=True)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, default=False)
    customer = models.ForeignKey(User, on_delete=models.CASCADE, default=False)
    quantity = models.IntegerField(default=1)
    date_ordered = models.DateTimeField(auto_now_add=True)
    total_price = models.DecimalField(max_digits=6, decimal_places=2, default=0.0)


