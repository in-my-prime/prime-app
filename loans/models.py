from django.db import models

from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup, Membership


class Loan(UUIDTimeStampedModel):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        DISBURSED = "DISBURSED", "Disbursed"
        CLOSED = "CLOSED", "Closed"
        DEFAULTED = "DEFAULTED", "Defaulted"

    group = models.ForeignKey(ChamaGroup, related_name="loans", on_delete=models.CASCADE)
    borrower = models.ForeignKey(Membership, related_name="borrowed_loans", on_delete=models.CASCADE)
    approved_by = models.ForeignKey(Membership, related_name="approved_loans", null=True, blank=True, on_delete=models.SET_NULL)
    principal = models.DecimalField(max_digits=12, decimal_places=2)
    interest_rate = models.DecimalField(max_digits=5, decimal_places=2, default=10)
    term_months = models.PositiveIntegerField(default=3)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    disbursed_at = models.DateTimeField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    purpose = models.CharField(max_length=150, blank=True)

    @property
    def expected_total(self):
        return self.principal + ((self.interest_rate / 100) * self.principal)


class LoanRepayment(UUIDTimeStampedModel):
    loan = models.ForeignKey(Loan, related_name="repayments", on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    paid_on = models.DateField()
    reference = models.CharField(max_length=120, blank=True)
