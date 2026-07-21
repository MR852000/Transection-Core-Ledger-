from rest_framework import viewsets, permissions
from .models import Account, JournalEntry
from .serializers import AccountSerializer, JournalEntrySerializer


class AccountViewSet(viewsets.ModelViewSet):
    queryset = Account.objects.all().order_by("name")
    serializer_class = AccountSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class JournalEntryViewSet(viewsets.ModelViewSet):
    queryset = JournalEntry.objects.select_related("debit_account", "credit_account").all()
    serializer_class = JournalEntrySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
