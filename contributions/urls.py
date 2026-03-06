from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ContributionViewSet, GroupExpenseViewSet, RotationalPayoutViewSet, WelfareFundEntryViewSet

router = DefaultRouter()
router.register("items", ContributionViewSet, basename="contribution")
router.register("welfare", WelfareFundEntryViewSet, basename="welfare-entry")
router.register("expenses", GroupExpenseViewSet, basename="group-expense")
router.register("rotational-payouts", RotationalPayoutViewSet, basename="rotational-payout")

urlpatterns = [path("", include(router.urls))]
