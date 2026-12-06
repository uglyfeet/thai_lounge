
from django.utils import timezone
from django import forms

from treatments.models import Treatment
from .models import Booking
from datetime import datetime, timedelta, time


class BookingForm(forms.ModelForm):
    """Form for creating and editing customer bookings."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        treatments = Treatment.objects.filter(active=True)

        if self.instance.pk:
            treatments = (
                treatments |
                Treatment.objects.filter(
                    pk=self.instance.treatment_id
                )
            )

        self.fields['treatment'].queryset = treatments

    TIME_CHOICES = [
        (f'{hour:02d}:{minute:02d}', f'{hour:02d}:{minute:02d}')
        for hour in range(10, 20)
        for minute in (0, 30)
    ]

    booking_time = forms.TypedChoiceField(
        choices=TIME_CHOICES,
        label='Appointment Time',
        coerce=lambda value: datetime.strptime(
            value, '%H:%M'
        ).time()
    )

    class Meta:
        model = Booking
        fields = ['treatment', 'booking_date', 'booking_time']

        widgets = {
            'booking_date': forms.DateInput(
                attrs={'type': 'date'}
            ),
        }

    def clean_booking_date(self):
        """Prevent bookings from being made in the past."""

        booking_date = self.cleaned_data['booking_date']

        if booking_date < timezone.localdate():
            raise forms.ValidationError(
                "You cannot book a treatment in the past."
            )

        return booking_date

    def clean(self):
        """Prevent overlapping treatment bookings."""

        cleaned_data = super().clean()

        treatment = cleaned_data.get('treatment')
        booking_date = cleaned_data.get('booking_date')
        booking_time = cleaned_data.get('booking_time')

        if not all([treatment, booking_date, booking_time]):
            return cleaned_data

        closing_time = datetime.combine(
            booking_date,
            time(20, 0)
        )

        new_start = datetime.combine(
            booking_date,
            booking_time
        )

        new_end = new_start + timedelta(
            minutes=treatment.duration
        )

        if new_end > closing_time:
            self.add_error(
                'booking_time',
                'This treatment would finish after closing time (20:00).'
            )
            return cleaned_data

        existing_bookings = Booking.objects.filter(
            booking_date=booking_date
        ).exclude(
            pk=self.instance.pk
        ).select_related('treatment')

        for booking in existing_bookings:
            existing_start = datetime.combine(
                booking.booking_date,
                booking.booking_time
            )
            existing_end = existing_start + timedelta(
                minutes=booking.treatment.duration
            )

            if (
                new_start < existing_end
                and new_end > existing_start
            ):
                self.add_error(
                    'booking_time',
                    'This appointment time is already occupied. '
                    'Please choose another time.'
                )
                break

        return cleaned_data
