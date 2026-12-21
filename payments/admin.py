
from django.contrib import admin
from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = (
        'booking_reference',
        'customer',
        'treatment',
        'amount',
        'credit_amount',
        'stripe_amount',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = (
        'booking__reference',
        'booking__customer__username',
    )

    @admin.display(description='Booking Reference')
    def booking_reference(self, obj):
        return obj.booking.reference

    @admin.display(description='Customer')
    def customer(self, obj):
        return obj.booking.customer

    @admin.display(description='Treatment')
    def treatment(self, obj):
        return obj.booking.treatment
