from rest_framework import serializers

from .models import ContributionTrendPrediction, CreditScoreSnapshot, RiskAlert


class ContributionTrendPredictionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContributionTrendPrediction
        fields = "__all__"


class CreditScoreSnapshotSerializer(serializers.ModelSerializer):
    class Meta:
        model = CreditScoreSnapshot
        fields = "__all__"


class RiskAlertSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskAlert
        fields = "__all__"
