from django.db import models

from core.fields import EncryptedTextField
from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup, Membership


class PaymentRequest(UUIDTimeStampedModel):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        ACCEPTED = "ACCEPTED", "Accepted"
        FAILED = "FAILED", "Failed"

    group = models.ForeignKey(ChamaGroup, related_name="payment_requests", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="payment_requests", on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=20)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    account_reference = models.CharField(max_length=120)
    checkout_request_id = models.CharField(max_length=120, blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    response_payload = EncryptedTextField(blank=True)


class PaymentTransaction(UUIDTimeStampedModel):
    class Channel(models.TextChoices):
        MPESA = "MPESA", "M-Pesa"
        CARD = "CARD", "Card"
        BANK = "BANK", "Bank"

    class Status(models.TextChoices):
        SUCCESS = "SUCCESS", "Success"
        PENDING = "PENDING", "Pending"
        FAILED = "FAILED", "Failed"

    group = models.ForeignKey(ChamaGroup, related_name="transactions", on_delete=models.CASCADE)
    member = models.ForeignKey(Membership, related_name="transactions", null=True, blank=True, on_delete=models.SET_NULL)
    request = models.ForeignKey(PaymentRequest, related_name="transactions", null=True, blank=True, on_delete=models.SET_NULL)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    transaction_date = models.DateTimeField()
    channel = models.CharField(max_length=20, choices=Channel.choices, default=Channel.MPESA)
    external_reference = models.CharField(max_length=120, unique=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    reconciled = models.BooleanField(default=False)


class MpesaCallbackLog(UUIDTimeStampedModel):
    payload = EncryptedTextField()
    checkout_request_id = models.CharField(max_length=120, blank=True)
    result_code = models.IntegerField(default=-1)
