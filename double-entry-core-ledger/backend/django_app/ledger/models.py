from django.db import models


class Account(models.Model):
    class AccountType(models.TextChoices):
        ASSET = "ASSET", "Asset"
        LIABILITY = "LIABILITY", "Liability"
        EQUITY = "EQUITY", "Equity"
        REVENUE = "REVENUE", "Revenue"
        EXPENSE = "EXPENSE", "Expense"

    name = models.CharField(max_length=120, unique=True)
    account_type = models.CharField(max_length=20, choices=AccountType.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.account_type})"


class JournalEntry(models.Model):
    """A single balanced double-entry transaction: one debit + one credit line."""

    debit_account = models.ForeignKey(Account, related_name="debit_entries", on_delete=models.PROTECT)
    credit_account = models.ForeignKey(Account, related_name="credit_entries", on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=18, decimal_places=2)
    memo = models.CharField(max_length=255, blank=True)
    external_tx_id = models.CharField(max_length=120, blank=True, help_text="Bank feed transaction id, if any")
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.amount} : {self.debit_account} -> {self.credit_account}"
