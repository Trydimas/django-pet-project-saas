from django.contrib import admin
from .models import Subscription

@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'user', 'category', 'amount', 'currency', 'billing_period', 'next_charge_date', 'status')
    list_filter = ('status', 'billing_period', 'currency')
    search_fields = ('title', 'user__email')
