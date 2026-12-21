from django.urls import path
from . import views


urlpatterns = [
    path(
        'options/<int:booking_id>/',
        views.payment_options,
        name='payment_options'
    ),
    path(
        'credit/<int:booking_id>/',
        views.pay_with_credit,
        name='pay_with_credit'
    ),
    path(
        'checkout/<int:booking_id>/',
        views.create_checkout_session,
        name='create_checkout_session'
    ),
    path(
        'success/',
        views.payment_success,
        name='payment_success'
    ),
    path(
        'cancel/',
        views.payment_cancel,
        name='payment_cancel'
    ),
]
