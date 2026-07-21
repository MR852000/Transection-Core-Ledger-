from django.contrib import admin
from .models import Account, JournalEntry


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = ("name", "account_type", "is_active", "created_at")
    list_filter = ("account_type", "is_active")
    search_fields = ("name",)


@admin.register(JournalEntry)
class JournalEntryAdmin(admin.ModelAdmin):
    list_display = ("id", "debit_account", "credit_account", "amount", "created_at")
    list_filter = ("created_at",)
    search_fields = ("memo", "external_tx_id")
