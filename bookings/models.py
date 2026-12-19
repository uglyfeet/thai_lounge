
import secrets
import string

from django.db import models
from django.contrib.auth.models import User
from treatments.models import Treatment


def generate_booking_reference():
    """Generate a unique booking reference."""
    characters = string.ascii_uppercase + string.digits

    while True:
        reference = 'TL-' + ''.join(
            secrets.choice(characters) for _ in range(6)
        )

        if not Booking.objects.filter(reference=reference).exists():
            return reference


class Booking(models.Model):
    """Model representing a customer treatment booking."""

    STATUS_CHOICES = [
        ('confirmed', 'Confirmed'),
        ('cancelled', 'Cancelled'),
        ('amended', 'Amended'),
    ]

    customer = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='bookings'
    )
    treatment = models.ForeignKey(
        Treatment,
        on_delete=models.PROTECT
    )
    reference = models.CharField(
        max_length=9,
        unique=True,
        default=generate_booking_reference,
        editable=False
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='confirmed'
    )
    booking_date = models.DateField()
    booking_time = models.TimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer.username} - {self.treatment.name}"
