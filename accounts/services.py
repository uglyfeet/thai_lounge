
from decimal import Decimal, InvalidOperation

from django.core.exceptions import ValidationError
from django.db import transaction

from .models import CreditAccount, CreditTransaction


@transaction.atomic
def record_credit_transaction(
    account_id,
    amount,
    transaction_type,
    description,
    booking=None,
    stripe_reference='',
    idempotency_key=None
):
    """Safely record a credit or debit transaction."""

    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, TypeError, ValueError):
        raise ValidationError("Invalid transaction amount.")

    if not amount.is_finite() or amount == 0:
        raise ValidationError("Transaction amount must be valid and non-zero.")

    if transaction_type not in dict(CreditTransaction.TRANSACTION_TYPES):
        raise ValidationError("Invalid transaction type.")

    if transaction_type in ('credit', 'refund') and amount < 0:
        raise ValidationError("Credits and refunds must be positive.")

    if transaction_type == 'debit' and amount > 0:
        raise ValidationError("Debits must be negative.")

    if not description.strip():
        raise ValidationError("A transaction description is required.")

    account = CreditAccount.objects.select_for_update().get(
        pk=account_id
    )

    if idempotency_key:
        existing = CreditTransaction.objects.filter(
            idempotency_key=idempotency_key
        ).first()

        if existing:
            if (
                existing.account_id != account.id
                or existing.amount != amount
                or existing.transaction_type != transaction_type
            ):
                raise ValidationError(
                    "This transaction key has already been used."
                )

            return existing

    new_balance = account.balance + amount

    if new_balance < 0:
        raise ValidationError(
            "Insufficient account credit for this transaction."
        )

    return CreditTransaction.objects.create(
        account=account,
        amount=amount,
        transaction_type=transaction_type,
        description=description,
        booking=booking,
        stripe_reference=stripe_reference,
        idempotency_key=idempotency_key
    )
