
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email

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


class GiftCreditForm(forms.Form):
    recipient_email = forms.EmailField(
        label='Recipient email address'
    )
    amount = forms.DecimalField(
        label='Gift amount (£)',
        min_value=1.00,
        max_value=500.00,
        decimal_places=2,
        max_digits=6,
        widget=forms.NumberInput(attrs={
            'step': '0.01',
            'placeholder': '00.00'
        })
    )
    sender_name = forms.CharField(
        label='Your name (optional)',
        max_length=100,
        required=False
    )
    message = forms.CharField(
        label='Gift message (optional)',
        max_length=500,
        required=False,
        widget=forms.Textarea(attrs={
            'rows': 4,
            'placeholder': 'Add a personal message'
        })
    )
