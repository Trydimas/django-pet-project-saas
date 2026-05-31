from django.contrib import admin
from .models import Notification

@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('id', 'subscription', 'channel', 'send_at', 'sent_at', 'status')
    list_filter = ('channel', 'status')
    search_fields = ('subscription__title', 'subscription__user__email')
