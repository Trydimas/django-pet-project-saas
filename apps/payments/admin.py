from django.contrib import admin
from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('id', 'subscription', 'amount', 'paid_at', 'status')
    list_filter = ('status',)
    search_fields = ('subscription__title', 'subscription__user__email')
