from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Donation

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

class DonationForm(forms.ModelForm):
    class Meta:
        model = Donation
        fields = ["food_name", "quantity", "description", "pickup_address"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }
