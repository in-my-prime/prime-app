from django.contrib import admin

from .models import ContributionTrendPrediction, CreditScoreSnapshot, RiskAlert

admin.site.register(ContributionTrendPrediction)
admin.site.register(CreditScoreSnapshot)
admin.site.register(RiskAlert)
