from django.db import models
from bookings.models import Booking


class Payment(models.Model):
    """Model representing a payment for a booking."""

    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE,
        related_name='payment'
    )
    stripe_payment_id = models.CharField(
        max_length=255,
        blank=True
    )
    amount = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )

    credit_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )
    stripe_amount = models.DecimalField(
        max_digits=8,
        decimal_places=2,
        default=0
    )
    status = models.CharField(
        max_length=20,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for booking {self.booking.id}"
