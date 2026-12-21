import stripe

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from bookings.models import Booking
from accounts.models import CreditAccount
from .models import Payment
from django.core.exceptions import ValidationError
from django.db import transaction

from accounts.services import record_credit_transaction


@login_required
def payment_options(request, booking_id):
    """Display payment options for a customer booking."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    credit_account, created = CreditAccount.objects.get_or_create(
        customer=request.user
    )

    return render(
        request,
        'payments/payment_options.html',
        {
            'booking': booking,
            'credit_balance': credit_account.balance
        }
    )


@login_required
def pay_with_credit(request, booking_id):
    """Pay for a booking using account credit."""
    if request.method != 'POST':
        return redirect('payment_options', booking_id=booking_id)
    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    payment, created = Payment.objects.get_or_create(
        booking=booking,
        defaults={
            'amount': booking.treatment.price,
            'status': 'pending'
        }
    )

    if payment.status == 'paid':
        return redirect('my_bookings')

    credit_account, created = CreditAccount.objects.get_or_create(
        customer=request.user
    )

    try:
        with transaction.atomic():
            record_credit_transaction(
                account_id=credit_account.id,
                amount=-payment.amount,
                transaction_type='debit',
                description='Payment for booking',
                booking=booking,
                idempotency_key=f'booking-{booking.id}-payment'
            )

            payment.credit_amount = payment.amount
            payment.stripe_amount = 0
            payment.status = 'paid'
            payment.save()

    except ValidationError:
        return render(
            request,
            'payments/payment_options.html',
            {
                'booking': booking,
                'credit_balance': credit_account.balance,
                'error': 'You do not have enough account credit.'
            }
        )

    return redirect('my_bookings')


@login_required
def create_checkout_session(request, booking_id):
    """Create a Stripe Checkout session for a customer booking."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    stripe.api_key = settings.STRIPE_SECRET_KEY

    payment, created = Payment.objects.get_or_create(
        booking=booking,
        defaults={
            'amount': booking.treatment.price,
            'status': 'pending'
        }
    )

    if payment.status == 'paid':
        return redirect('my_bookings')

    session = stripe.checkout.Session.create(
        line_items=[{
            'price_data': {
                'currency': 'gbp',
                'product_data': {
                    'name': booking.treatment.name,
                },
                'unit_amount': int(payment.amount * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        client_reference_id=str(booking.id),
        metadata={'booking_id': str(booking.id)},
        success_url=request.build_absolute_uri(
            reverse('payment_success')
        ) + '?session_id={CHECKOUT_SESSION_ID}',
        cancel_url=request.build_absolute_uri(
            reverse('payment_cancel')
        ),
    )

    payment.stripe_payment_id = session.id
    payment.save(update_fields=['stripe_payment_id'])

    return redirect(session.url)


@login_required
def payment_success(request):
    """Verify a successful Stripe payment."""

    session_id = request.GET.get('session_id')

    if not session_id:
        return redirect('my_bookings')

    stripe.api_key = settings.STRIPE_SECRET_KEY

    session = stripe.checkout.Session.retrieve(session_id)

    payment = get_object_or_404(
        Payment,
        stripe_payment_id=session_id,
        booking__customer=request.user
    )

    if (
        session.payment_status == 'paid'
        and session.metadata.booking_id == str(payment.booking.id)
        and session.amount_total == int(payment.amount * 100)
        and session.currency == 'gbp'
    ):
        payment.status = 'paid'
        payment.save(update_fields=['status'])

    return render(
        request,
        'payments/payment_success.html',
        {'payment': payment}
    )


@login_required
def payment_cancel(request):
    """Display a message when a customer cancels payment."""

    return render(
        request,
        'payments/payment_cancel.html'
    )
