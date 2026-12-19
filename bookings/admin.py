
from django.contrib import admin
from .models import Booking
from payments.models import Payment


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        'reference',
        'customer',
        'treatment',
        'booking_date',
        'booking_time',
        'status',
        'payment_status',
    )

    list_filter = ('status', 'booking_date')
    search_fields = ('reference', 'customer__username')
    readonly_fields = ('reference',)

    @admin.display(description='Payment Status')
    def payment_status(self, obj):
        try:
            return obj.payment.status.capitalize()
        except Payment.DoesNotExist:
            return 'Unpaid'
