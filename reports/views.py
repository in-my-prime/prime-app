from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from groups.models import ChamaGroup
from groups.permissions import GroupRolePermission

from .models import AuditLog, GeneratedReport
from .serializers import AuditLogSerializer, GeneratedReportSerializer
from .services import export_contribution_statement


class AuditLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AuditLog.objects.select_related("actor", "group")
    serializer_class = AuditLogSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "action", "model_name"]
    object_group_path = "group"


class GeneratedReportViewSet(viewsets.ModelViewSet):
    queryset = GeneratedReport.objects.select_related("group", "generated_by")
    serializer_class = GeneratedReportSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "output_format"]
    object_group_path = "group"
    group_data_field = "group_id"

    @action(detail=False, methods=["post"], url_path="export-group-contributions")
    def export_group_contributions(self, request):
        group = ChamaGroup.objects.get(id=request.data.get("group_id"))
        output_format = request.data.get("output_format", GeneratedReport.Format.XLSX)
        file_path = export_contribution_statement(group, fmt=output_format)
        report = GeneratedReport.objects.create(
            group=group,
            generated_by=request.user,
            report_type="Contribution Statement",
            output_format=output_format,
            file_path=file_path,
        )
        return Response(self.get_serializer(report).data)
