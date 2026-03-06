from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import LoanRepaymentViewSet, LoanViewSet

router = DefaultRouter()
router.register("items", LoanViewSet, basename="loan")
router.register("repayments", LoanRepaymentViewSet, basename="loan-repayment")

urlpatterns = [path("", include(router.urls))]
