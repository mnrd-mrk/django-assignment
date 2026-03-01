from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from .models import MaintenanceLog

class CustomCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'role')

class MaintenanceLogForm(forms.ModelForm):
    class Meta:
        model = MaintenanceLog
        fields = ['service_date', 'description', 'cost']