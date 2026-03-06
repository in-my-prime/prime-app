from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import MpesaCallbackViewSet, PaymentRequestViewSet, PaymentTransactionViewSet

router = DefaultRouter()
router.register("requests", PaymentRequestViewSet, basename="payment-request")
router.register("transactions", PaymentTransactionViewSet, basename="payment-transaction")
router.register("mpesa-callback", MpesaCallbackViewSet, basename="mpesa-callback")

urlpatterns = [path("", include(router.urls))]
