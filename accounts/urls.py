from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path(
        'register/verification/',
        views.register_verification,
        name='register_verification'
    ),
    path('my-account/', views.my_account, name='my_account'),
    path(
        'add-credit/',
        views.credit_top_up,
        name='credit_top_up'
    ),
    path(
        'add-credit/success/',
        views.credit_top_up_success,
        name='credit_top_up_success'
    ),
    path(
        'gift-credit/',
        views.gift_credit,
        name='gift_credit'
    ),
    path(
        'gift-credit/success/',
        views.gift_credit_success,
        name='gift_credit_success'
    ),
]
