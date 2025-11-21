from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.forms import ModelForm, ModelChoiceField
from .models import *
from django.db import transaction
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import datetime


class UserSignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['user_type', 'username', 'first_name', 'last_name']

    @transaction.atomic
    def save(self):
        user = super().save(commit=False)
        user.is_admin = False
        user.save()
        return user



class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super(UserLoginForm, self).__init__(*args, **kwargs)
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Your password'}))



class EventCreation(ModelForm):
    class Meta:
        model = Event
        fields = ['name', 'description', 'date', 'price']


class EventBooking(ModelForm):
    class Meta:
        model = Ticket
        fields = ['event', 'quantity']