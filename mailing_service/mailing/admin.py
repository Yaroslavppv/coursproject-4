from django.contrib import admin
from .models import MailRecipient, Message, Mailing, MailingLog

# Register your models here.

@admin.register(MailRecipient)
class MailRecipientAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'email', 'comment')
    search_fields = ('full_name', 'email')

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'subject')
    search_fields = ('subject', 'body')

@admin.register(Mailing)
class MailingAdmin(admin.ModelAdmin):
    list_display = ('id', 'start_time', 'end_time', 'get_status', 'message')
    filter_horizontal = ('recipients',)

    def get_status(self, obj):
        return obj.status
    get_status.short_description = 'Статус'

@admin.register(MailingLog)
class MailingLogAdmin(admin.ModelAdmin):
    list_display = ('id', 'mailing', 'attempt_time', 'status')
    list_filter = ('status', 'attempt_time')
    readonly_fields = ('mailing', 'attempt_time', 'status', 'server_response')