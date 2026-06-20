from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('id', 'email', 'username', 'is_verified', 'is_active', 'is_staff')
    list_filter = ('is_verified', 'is_active', 'is_staff')

    fieldsets = UserAdmin.fieldsets + (
        ('Дополнительные настройки ТЗ', {'fields': ('is_verified', 'email_verification_token')}),
    )
