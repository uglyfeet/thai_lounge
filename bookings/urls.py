from django.urls import path
from . import views

urlpatterns = [
    path('create/', views.create_booking, name='create_booking'),
    path(
        'create/<int:treatment_id>/',
        views.create_booking,
        name='create_booking_for_treatment'
    ),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('edit/<int:booking_id>/', views.edit_booking, name='edit_booking'),
    path(
        'cancel/<int:booking_id>/',
        views.cancel_booking,
        name='cancel_booking'
    ),
]
