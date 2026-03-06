from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import AuditLogViewSet, GeneratedReportViewSet

router = DefaultRouter()
router.register("audit-logs", AuditLogViewSet, basename="audit-log")
router.register("generated", GeneratedReportViewSet, basename="generated-report")

urlpatterns = [path("", include(router.urls))]
