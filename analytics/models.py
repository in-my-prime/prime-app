from django.db import models

from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup, Membership


class ContributionTrendPrediction(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="trend_predictions", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="trend_predictions", null=True, blank=True, on_delete=models.SET_NULL)
    horizon_months = models.PositiveIntegerField(default=3)
    predicted_amount = models.DecimalField(max_digits=12, decimal_places=2)
    model_version = models.CharField(max_length=50, default="linear-regression-v1")
    confidence = models.DecimalField(max_digits=5, decimal_places=2, default=0)


class CreditScoreSnapshot(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="credit_scores", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="credit_scores", on_delete=models.CASCADE)
    score = models.PositiveIntegerField()
    risk_level = models.CharField(max_length=20)
    rationale = models.TextField(blank=True)


class RiskAlert(UUIDTimeStampedModel):
    class Severity(models.TextChoices):
        LOW = "LOW", "Low"
        MEDIUM = "MEDIUM", "Medium"
        HIGH = "HIGH", "High"

    group = models.ForeignKey(ChamaGroup, related_name="risk_alerts", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="risk_alerts", null=True, blank=True, on_delete=models.SET_NULL)
    severity = models.CharField(max_length=10, choices=Severity.choices)
    title = models.CharField(max_length=120)
    details = models.TextField()
    resolved = models.BooleanField(default=False)
