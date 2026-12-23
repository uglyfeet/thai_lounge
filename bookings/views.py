from treatments.models import Treatment
from django.db import transaction
from payments.models import Payment
from accounts.models import CreditAccount
from accounts.services import record_credit_transaction
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from .forms import BookingForm
from .models import Booking


@login_required
def create_booking(request, treatment_id=None):
    """Allow a customer to create a treatment booking."""

    if request.method == 'POST':
        form = BookingForm(request.POST)

        if form.is_valid():
            booking = form.save(commit=False)
            booking.customer = request.user
            booking.save()
            return redirect('my_bookings')
    else:
        form = BookingForm()

        if treatment_id:
            form.fields['treatment'].initial = get_object_or_404(
                Treatment,
                id=treatment_id,
                active=True
            )

    return render(request, 'bookings/create_booking.html', {
        'form': form
    })


@login_required
def my_bookings(request):
    """Display bookings belonging to the logged-in customer."""

    bookings = Booking.objects.filter(
        customer=request.user
    ).exclude(
        status='cancelled'
    ).order_by('booking_date', 'booking_time')

    return render(request, 'bookings/my_bookings.html', {
        'bookings': bookings
    })


@login_required
def edit_booking(request, booking_id):
    """Allow a customer to edit their own booking."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    if booking.status == 'cancelled':
        return redirect('my_bookings')

    if request.method == 'POST':
        form = BookingForm(request.POST, instance=booking)

        if form.is_valid():
            form.save()
            return redirect('my_bookings')
    else:
        form = BookingForm(instance=booking)

    return render(request, 'bookings/edit_booking.html', {
        'form': form,
        'booking': booking
    })


@login_required
def cancel_booking(request, booking_id):
    """Allow a customer to cancel their own booking."""

    booking = get_object_or_404(
        Booking,
        id=booking_id,
        customer=request.user
    )

    if booking.status == 'cancelled':
        return redirect('my_bookings')

    if request.method == 'POST':
        with transaction.atomic():
            booking = Booking.objects.select_for_update().get(
                pk=booking.pk
            )

            if booking.status == 'cancelled':
                return redirect('my_bookings')

            try:
                payment = booking.payment
            except Payment.DoesNotExist:
                payment = None

            credited_amount = 0

            if payment and payment.status == 'paid':
                account, created = CreditAccount.objects.get_or_create(
                    customer=request.user
                )

                record_credit_transaction(
                    account_id=account.id,
                    amount=payment.amount,
                    transaction_type='refund',
                    description=(
                        f'Credit for cancelled booking '
                        f'{booking.reference}'
                    ),
                    booking=booking,
                    idempotency_key=f'cancel_{booking.id}'
                )

                credited_amount = payment.amount

            booking.status = 'cancelled'
            booking.save(update_fields=['status'])

        return render(
            request,
            'bookings/cancel_booking_success.html',
            {
                'booking': booking,
                'credited_amount': credited_amount,
                'balance': account.balance if credited_amount else None,
            }
        )

    return render(request, 'bookings/cancel_booking.html', {
        'booking': booking
    })
