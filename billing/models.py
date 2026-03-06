from django.db import models

from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup
from payments.models import PaymentTransaction


class SubscriptionPlan(UUIDTimeStampedModel):
    class Tier(models.TextChoices):
        FREE = "FREE", "Free"
        BASIC = "BASIC", "Basic"
        PREMIUM = "PREMIUM", "Premium"

    name = models.CharField(max_length=80, unique=True)
    tier = models.CharField(max_length=20, choices=Tier.choices, unique=True)
    monthly_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    annual_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    max_members = models.PositiveIntegerField(default=25)
    ai_insights_enabled = models.BooleanField(default=False)
    priority_support = models.BooleanField(default=False)


class GroupSubscription(UUIDTimeStampedModel):
    class Status(models.TextChoices):
        ACTIVE = "ACTIVE", "Active"
        PAST_DUE = "PAST_DUE", "Past due"
        CANCELED = "CANCELED", "Canceled"
        TRIAL = "TRIAL", "Trial"

    group = models.OneToOneField(ChamaGroup, related_name="subscription", on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.PROTECT, related_name="subscriptions")
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TRIAL)
    started_on = models.DateField()
    renews_on = models.DateField()
    auto_renew = models.BooleanField(default=True)


class Invoice(UUIDTimeStampedModel):
    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        OPEN = "OPEN", "Open"
        PAID = "PAID", "Paid"
        VOID = "VOID", "Void"

    subscription = models.ForeignKey(GroupSubscription, related_name="invoices", on_delete=models.CASCADE)
    period_start = models.DateField()
    period_end = models.DateField()
    amount_due = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.OPEN)
    payment = models.ForeignKey(PaymentTransaction, null=True, blank=True, on_delete=models.SET_NULL)
