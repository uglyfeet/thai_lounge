
from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from bookings.models import Booking
from decimal import Decimal


class CreditAccount(models.Model):
    """Credit account belonging to one customer."""

    customer = models.OneToOneField(
        User,
        on_delete=models.PROTECT,
        related_name='credit_account'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Credit account for {self.customer.username}"

    @property
    def balance(self):
        """Calculate the balance from all credit transactions."""
        total = self.transactions.aggregate(
            total=models.Sum('amount')
        )['total']

        return total if total is not None else Decimal('0.00')


class CreditTransactionQuerySet(models.QuerySet):
    """Prevent existing transactions being changed or deleted."""

    def update(self, **kwargs):
        raise ValidationError(
            "Credit transactions cannot be edited."
        )

    def delete(self):
        raise ValidationError(
            "Credit transactions cannot be deleted."
        )


class CreditTransaction(models.Model):
    """Record a credit or debit on a customer's account."""

    TRANSACTION_TYPES = [
        ('credit', 'Credit'),
        ('debit', 'Debit'),
        ('refund', 'Refund'),
        ('adjustment', 'Adjustment'),
    ]

    objects = CreditTransactionQuerySet.as_manager()

    account = models.ForeignKey(
        CreditAccount,
        on_delete=models.PROTECT,
        related_name='transactions'
    )
    booking = models.ForeignKey(
        Booking,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name='credit_transactions'
    )
    amount = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )
    description = models.CharField(max_length=255)
    stripe_reference = models.CharField(
        max_length=255,
        blank=True
    )
    idempotency_key = models.CharField(
        max_length=100,
        unique=True,
        null=True,
        blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.pk and CreditTransaction.objects.filter(
            pk=self.pk
        ).exists():
            raise ValidationError(
                "Credit transactions cannot be edited."
            )

        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        raise ValidationError(
            "Credit transactions cannot be deleted."
        )

    def __str__(self):
        return (
            f"{self.get_transaction_type_display()} "
            f"£{self.amount} - {self.account.customer.username}"
        )


class GiftPurchase(models.Model):
    """Record a gift credit purchase."""

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
    ]

    recipient = models.ForeignKey(
        CreditAccount,
        on_delete=models.PROTECT,
        related_name='gifts_received'
    )
    amount = models.DecimalField(
        max_digits=8,
        decimal_places=2
    )
    sender_name = models.CharField(
        max_length=100,
        blank=True
    )
    message = models.CharField(
        max_length=500,
        blank=True
    )
    stripe_session_id = models.CharField(
        max_length=255,
        unique=True,
        blank=True
    )
    stripe_payment_intent = models.CharField(
        max_length=255,
        blank=True
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Gift of £{self.amount} for {self.recipient.customer.username}"
