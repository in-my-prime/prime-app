from django.conf import settings
from django.db import models

from core.fields import EncryptedTextField
from core.models import UUIDTimeStampedModel
from groups.models import ChamaGroup


class AuditLog(UUIDTimeStampedModel):
    actor = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    group = models.ForeignKey(ChamaGroup, null=True, blank=True, related_name="audit_logs", on_delete=models.SET_NULL)
    action = models.CharField(max_length=120)
    model_name = models.CharField(max_length=120)
    object_id = models.CharField(max_length=120)
    metadata = EncryptedTextField(blank=True)


class GeneratedReport(UUIDTimeStampedModel):
    class Format(models.TextChoices):
        PDF = "PDF", "PDF"
        XLSX = "XLSX", "Excel"

    group = models.ForeignKey(ChamaGroup, related_name="reports", on_delete=models.CASCADE)
    generated_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    report_type = models.CharField(max_length=120)
    output_format = models.CharField(max_length=10, choices=Format.choices)
    file_path = models.CharField(max_length=255)
