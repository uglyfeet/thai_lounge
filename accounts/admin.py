
from django.contrib import admin
from .models import CreditAccount, CreditTransaction


@admin.register(CreditAccount)
class CreditAccountAdmin(admin.ModelAdmin):
    list_display = ('customer', 'display_balance', 'created_at')
    search_fields = ('customer__username',)
    readonly_fields = ('customer', 'created_at', 'display_balance')

    @admin.display(description='Current Balance')
    def display_balance(self, obj):
        return f"£{obj.balance:.2f}"

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'account',
        'transaction_type',
        'amount',
        'booking',
        'description',
        'created_at',
    )

    list_filter = ('transaction_type', 'created_at')
    search_fields = (
        'account__customer__username',
        'description',
        'booking__reference',
    )

    readonly_fields = (
        'account',
        'booking',
        'amount',
        'transaction_type',
        'description',
        'stripe_reference',
        'created_at',
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False
