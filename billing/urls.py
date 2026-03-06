from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import GroupSubscriptionViewSet, InvoiceViewSet, SubscriptionPlanViewSet

router = DefaultRouter()
router.register("plans", SubscriptionPlanViewSet, basename="subscription-plan")
router.register("subscriptions", GroupSubscriptionViewSet, basename="group-subscription")
router.register("invoices", InvoiceViewSet, basename="invoice")

urlpatterns = [path("", include(router.urls))]
