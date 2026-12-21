import random

from django.contrib import messages
from django.contrib.auth import login
from django.core.mail import send_mail
from django.utils import timezone

import stripe

from django.contrib.auth.models import User
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.db import transaction
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from .forms import (
    RegistrationForm,
    CreditTopUpForm,
    GiftCreditForm,
)
from .models import CreditAccount, GiftPurchase
from .services import record_credit_transaction
from bookings.models import Booking
from django import forms


def register(request):
    """Register a new customer and send an email verification code."""

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data['email']
            user.is_active = False
            user.save()

            CreditAccount.objects.create(customer=user)

            verification_code = str(random.randint(100000, 999999))

            request.session['registration_code'] = verification_code
            request.session['registration_expiry'] = (
                timezone.now().timestamp() + 600
            )
            request.session['registration_user_id'] = user.id

            send_mail(
                'The Thai Lounge Account Verification',
                (
                    'Your verification code is: '
                    f'{verification_code}\n\n'
                    'This code expires in 10 minutes.'
                ),
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False,
            )

            messages.success(
                request,
                'A verification code has been sent to your email address.'
            )

            return redirect('register_verification')
    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def register_verification(request):
    """Verify a new customer's email address."""

    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        saved_code = request.session.get('registration_code')
        expiry = request.session.get('registration_expiry')

        if not expiry or timezone.now().timestamp() > expiry:
            messages.error(
                request,
                'Your verification code has expired. Please register again.'
            )
            return redirect('register')

        if code == saved_code and saved_code:
            user_id = request.session.get('registration_user_id')
            user = get_object_or_404(
                User,
                id=user_id,
                is_active=False
            )

            user.is_active = True
            user.save(update_fields=['is_active'])

            login(request, user)

            for key in [
                'registration_code',
                'registration_expiry',
                'registration_user_id',
            ]:
                request.session.pop(key, None)

            messages.success(
                request,
                'Your email address has been verified. '
                'Welcome to The Thai Lounge!'
            )
            return redirect('treatment_list')

        messages.error(request, 'The verification code is incorrect.')

    return render(request, 'accounts/register_verification.html')


@login_required
def my_account(request):
    account, created = CreditAccount.objects.get_or_create(
        customer=request.user
    )

    transactions = account.transactions.select_related(
        'booking'
    ).order_by('-created_at')

    bookings = Booking.objects.filter(
        customer=request.user
    ).select_related(
        'treatment'
    ).order_by('-booking_date', '-booking_time')

    context = {
        'account': account,
        'transactions': transactions,
        'bookings': bookings,
    }

    return render(request, 'accounts/my_account.html', context)


@login_required
def credit_top_up(request):
    account, created = CreditAccount.objects.get_or_create(
        customer=request.user
    )

    if request.method == 'POST':
        form = CreditTopUpForm(request.POST)

        if form.is_valid():
            amount = form.cleaned_data['amount']

            stripe.api_key = settings.STRIPE_SECRET_KEY

            session = stripe.checkout.Session.create(
                line_items=[{
                    'price_data': {
                        'currency': 'gbp',
                        'product_data': {
                            'name': 'Thai Lounge Account Credit',
                        },
                        'unit_amount': int(amount * 100),
                    },
                    'quantity': 1,
                }],
                mode='payment',
                client_reference_id=str(request.user.id),
                metadata={
                    'customer_id': str(request.user.id),
                    'amount': str(amount),
                    'payment_type': 'credit_top_up',
                },
                success_url=request.build_absolute_uri(
                    reverse('credit_top_up_success')
                ) + '?session_id={CHECKOUT_SESSION_ID}',
                cancel_url=request.build_absolute_uri(
                    reverse('credit_top_up')
                ),
            )

            return redirect(session.url)
    else:
        form = CreditTopUpForm()

    return render(
        request,
        'accounts/credit_top_up.html',
        {'form': form, 'account': account}
    )


@login_required
def credit_top_up_success(request):
    session_id = request.GET.get('session_id')

    if not session_id:
        return redirect('my_account')

    stripe.api_key = settings.STRIPE_SECRET_KEY

    session = stripe.checkout.Session.retrieve(session_id)

    if (
        session.mode != 'payment'
        or session.client_reference_id != str(request.user.id)
        or session.payment_status != 'paid'
        or getattr(session.metadata, 'payment_type', None) != 'credit_top_up'
        or getattr(
            session.metadata, 'customer_id', None
            ) != str(request.user.id)
        or session.currency != 'gbp'
        or not session.amount_total
        or session.amount_total <= 0
    ):
        return redirect('my_account')

    amount_value = getattr(session.metadata, 'amount', None)

    if not amount_value:
        return redirect('my_account')

    try:
        amount = CreditTopUpForm().fields['amount'].clean(
            amount_value
        )
    except forms.ValidationError:
        return redirect('my_account')

    if session.amount_total != int(amount * 100):
        return redirect('my_account')

    account = CreditAccount.objects.get(customer=request.user)

    record_credit_transaction(
        account_id=account.id,
        amount=amount,
        transaction_type='credit',
        description='Account credit top-up',
        stripe_reference=str(session.payment_intent or session.id),
        idempotency_key=f'topup_{session.id}'
    )

    return render(
        request,
        'accounts/credit_top_up_success.html',
        {'amount': amount, 'account': account}
    )


def gift_credit(request):
    """Allow anyone to purchase credit for an existing member."""

    if request.method == 'POST':
        form = GiftCreditForm(request.POST)

        if form.is_valid():
            recipient_email = form.cleaned_data['recipient_email']

            recipient_user = User.objects.filter(
                email__iexact=recipient_email
            ).first()

            if not recipient_user:
                form.add_error(
                    None,
                    "We couldn't process that gift. "
                    "Please check the recipient details."
                )
            else:
                account = CreditAccount.objects.filter(
                    customer=recipient_user
                ).first()

                if not account:
                    form.add_error(
                        None,
                        "We couldn't process that gift. "
                        "Please check the recipient details."
                    )
                else:
                    amount = form.cleaned_data['amount']

                    gift = GiftPurchase.objects.create(
                        recipient=account,
                        amount=amount,
                        sender_name=form.cleaned_data['sender_name'],
                        message=form.cleaned_data['message'],
                    )

                    stripe.api_key = settings.STRIPE_SECRET_KEY

                    session = stripe.checkout.Session.create(
                        line_items=[{
                            'price_data': {
                                'currency': 'gbp',
                                'product_data': {
                                    'name': 'Thai Lounge Gift Credit',
                                },
                                'unit_amount': int(amount * 100),
                            },
                            'quantity': 1,
                        }],
                        mode='payment',
                        metadata={
                            'gift_purchase_id': str(gift.id),
                            'payment_type': 'gift_credit',
                        },
                        success_url=request.build_absolute_uri(
                            reverse('gift_credit_success')
                        ) + '?session_id={CHECKOUT_SESSION_ID}',
                        cancel_url=request.build_absolute_uri(
                            reverse('gift_credit')
                        ),
                    )

                    gift.stripe_session_id = session.id
                    gift.save(update_fields=['stripe_session_id'])

                    return redirect(session.url)
    else:
        form = GiftCreditForm()

    return render(
        request,
        'accounts/gift_credit.html',
        {'form': form}
    )


def gift_credit_success(request):
    """Verify a gift payment and credit the recipient."""

    session_id = request.GET.get('session_id')

    if not session_id:
        return redirect('gift_credit')

    stripe.api_key = settings.STRIPE_SECRET_KEY

    session = stripe.checkout.Session.retrieve(session_id)

    if (
        session.mode != 'payment'
        or session.payment_status != 'paid'
        or getattr(
            session.metadata, 'payment_type', None
        ) != 'gift_credit'
        or session.currency != 'gbp'
        or not session.amount_total
        or session.amount_total <= 0
    ):
        return redirect('gift_credit')

    gift = GiftPurchase.objects.filter(
        stripe_session_id=session_id,
        id=session.metadata.gift_purchase_id
    ).first()

    if not gift or session.amount_total != int(gift.amount * 100):
        return redirect('gift_credit')

    with transaction.atomic():
        gift = GiftPurchase.objects.select_for_update().get(
            pk=gift.pk
        )

        if gift.status == 'pending':
            sender = gift.sender_name or 'A friend'
            description = f'Gift received from {sender}'

            if gift.message:
                description += f' - {gift.message}'

            record_credit_transaction(
                account_id=gift.recipient_id,
                amount=gift.amount,
                transaction_type='credit',
                description=description[:255],
                stripe_reference=str(
                    session.payment_intent or session.id
                ),
                idempotency_key=f'gift_{session.id}'
            )

            gift.status = 'paid'
            gift.stripe_payment_intent = str(
                session.payment_intent or ''
            )
            gift.save(update_fields=[
                'status',
                'stripe_payment_intent'
            ])

    return render(
        request,
        'accounts/gift_credit_success.html',
        {'amount': gift.amount}
    )
