from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import ContributionTrendPredictionViewSet, CreditScoreSnapshotViewSet, RiskAlertViewSet

router = DefaultRouter()
router.register("predictions", ContributionTrendPredictionViewSet, basename="contribution-prediction")
router.register("credit-scores", CreditScoreSnapshotViewSet, basename="credit-score")
router.register("risk-alerts", RiskAlertViewSet, basename="risk-alert")

urlpatterns = [path("", include(router.urls))]
