from django.contrib import admin

from .models import AuditLog, GeneratedReport

admin.site.register(AuditLog)
admin.site.register(GeneratedReport)
