import stripe

from django.conf import settings
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from bookings.models import Booking
from .models import Payment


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
