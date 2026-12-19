
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)


class Meta:
    model = User
    fields = ['username', 'email', 'password1', 'password2']


class CreditTopUpForm(forms.Form):
    amount = forms.DecimalField(
        label='Amount to add (£)',
        min_value=1.00,
        max_value=500.00,
        decimal_places=2,
        max_digits=6,
        widget=forms.NumberInput(attrs={
            'step': '0.01',
            'placeholder': '00.00'
        })
    )
