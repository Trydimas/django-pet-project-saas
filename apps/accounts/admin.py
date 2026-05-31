from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ('email', 'timezone', 'tariff', 'is_staff', 'created_at')
    search_fields = ('email',)
    ordering = ('email',)
    fieldsets = UserAdmin.fieldsets + (( 'SubControl', {'fields': ('timezone', 'tariff')}),)
    add_fieldsets = UserAdmin.add_fieldsets + (( 'SubControl', {'fields': ('email', 'timezone', 'tariff')}),)
