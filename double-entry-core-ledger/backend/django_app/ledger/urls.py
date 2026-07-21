from rest_framework.routers import DefaultRouter
from .views import AccountViewSet, JournalEntryViewSet

router = DefaultRouter()
router.register("accounts", AccountViewSet, basename="account")
router.register("entries", JournalEntryViewSet, basename="journalentry")

urlpatterns = router.urls
