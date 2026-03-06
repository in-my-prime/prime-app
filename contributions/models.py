from django.db import models

from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup, Membership


class Contribution(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="contributions", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="contributions", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    contribution_month = models.DateField()
    paid_at = models.DateTimeField(null=True, blank=True)
    source = models.CharField(max_length=30, default="MANUAL")
    reference = models.CharField(max_length=120, blank=True)


class WelfareFundEntry(UUIDTimeStampedModel):
    class EntryType(models.TextChoices):
        DEPOSIT = "DEPOSIT", "Deposit"
        WITHDRAWAL = "WITHDRAWAL", "Withdrawal"

    group = models.ForeignKey(ChamaGroup, related_name="welfare_entries", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="welfare_entries", on_delete=models.SET_NULL, null=True, blank=True)
    entry_type = models.CharField(max_length=20, choices=EntryType.choices)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    notes = models.TextField(blank=True)


class GroupExpense(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="expenses", on_delete=models.CASCADE)
    category = models.CharField(max_length=80)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    expense_date = models.DateField()
    description = models.TextField(blank=True)
    approved_by = models.ForeignKey(Membership, null=True, blank=True, related_name="approved_expenses", on_delete=models.SET_NULL)


class RotationalPayout(UUIDTimeStampedModel):
    group = models.ForeignKey(ChamaGroup, related_name="rotational_payouts", on_delete=models.CASCADE)
    beneficiary = models.ForeignKey(Membership, related_name="rotational_benefits", on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    payout_cycle = models.PositiveIntegerField()
    payout_date = models.DateField()
    is_processed = models.BooleanField(default=False)
