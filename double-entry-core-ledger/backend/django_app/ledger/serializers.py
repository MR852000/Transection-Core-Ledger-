from rest_framework import serializers
from .models import Account, JournalEntry


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ["id", "name", "account_type", "is_active", "created_at"]


class JournalEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = JournalEntry
        fields = [
            "id",
            "debit_account",
            "credit_account",
            "amount",
            "memo",
            "external_tx_id",
            "created_at",
        ]

    def validate(self, attrs):
        if attrs["debit_account"] == attrs["credit_account"]:
            raise serializers.ValidationError("Debit and credit accounts must differ.")
        if attrs["amount"] <= 0:
            raise serializers.ValidationError("Amount must be positive.")
        return attrs
