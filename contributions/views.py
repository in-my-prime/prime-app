from rest_framework import permissions, viewsets

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import Contribution, GroupExpense, RotationalPayout, WelfareFundEntry
from .serializers import (
    ContributionSerializer,
    GroupExpenseSerializer,
    RotationalPayoutSerializer,
    WelfareFundEntrySerializer,
)


class ContributionViewSet(viewsets.ModelViewSet):
    queryset = Contribution.objects.select_related("group", "member")
    serializer_class = ContributionSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "member", "source"]
    ordering_fields = ["contribution_month", "amount", "created_at"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class WelfareFundEntryViewSet(viewsets.ModelViewSet):
    queryset = WelfareFundEntry.objects.select_related("group", "member")
    serializer_class = WelfareFundEntrySerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "entry_type"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class GroupExpenseViewSet(viewsets.ModelViewSet):
    queryset = GroupExpense.objects.select_related("group", "approved_by")
    serializer_class = GroupExpenseSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "category"]
    ordering_fields = ["expense_date", "amount"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class RotationalPayoutViewSet(viewsets.ModelViewSet):
    queryset = RotationalPayout.objects.select_related("group", "beneficiary")
    serializer_class = RotationalPayoutSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "beneficiary", "is_processed"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"
