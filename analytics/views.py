from rest_framework import permissions, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import ContributionTrendPrediction, CreditScoreSnapshot, RiskAlert
from .serializers import (
    ContributionTrendPredictionSerializer,
    CreditScoreSnapshotSerializer,
    RiskAlertSerializer,
)
from .services import create_group_risk_alert, generate_credit_score, predict_member_contribution


def resolve_membership_group_id(membership_id):
    if not membership_id:
        return None
    group_id = Membership.objects.filter(id=membership_id).values_list("group_id", flat=True).first()
    return group_id or membership_id


class ContributionTrendPredictionViewSet(viewsets.ModelViewSet):
    queryset = ContributionTrendPrediction.objects.select_related("group", "member")
    serializer_class = ContributionTrendPredictionSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "member"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"
    group_data_field = "membership_id"
    group_create_resolver = staticmethod(resolve_membership_group_id)

    @action(detail=False, methods=["post"], url_path="run-member-prediction")
    def run_member_prediction(self, request):
        membership_id = request.data.get("membership_id")
        horizon = int(request.data.get("horizon_months", 3))
        member = Membership.objects.get(id=membership_id)
        predicted_amount, confidence = predict_member_contribution(member, horizon_months=horizon)
        obj = ContributionTrendPrediction.objects.create(
            group=member.group,
            member=member,
            horizon_months=horizon,
            predicted_amount=predicted_amount,
            confidence=confidence,
        )
        return Response(self.get_serializer(obj).data)


class CreditScoreSnapshotViewSet(viewsets.ModelViewSet):
    queryset = CreditScoreSnapshot.objects.select_related("group", "member")
    serializer_class = CreditScoreSnapshotSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "member", "risk_level"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"
    group_data_field = "membership_id"
    group_create_resolver = staticmethod(resolve_membership_group_id)

    @action(detail=False, methods=["post"], url_path="run-credit-score")
    def run_credit_score(self, request):
        member = Membership.objects.get(id=request.data.get("membership_id"))
        obj = generate_credit_score(member)
        return Response(self.get_serializer(obj).data)


class RiskAlertViewSet(viewsets.ModelViewSet):
    queryset = RiskAlert.objects.select_related("group", "member")
    serializer_class = RiskAlertSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "severity", "resolved"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"
    group_data_field = "membership_id"
    group_create_resolver = staticmethod(resolve_membership_group_id)

    @action(detail=False, methods=["post"], url_path="run-group-risk")
    def run_group_risk(self, request):
        membership = Membership.objects.get(id=request.data.get("membership_id"))
        alert = create_group_risk_alert(membership.group)
        if not alert:
            return Response({"detail": "No high-risk alert created."})
        return Response(self.get_serializer(alert).data)
