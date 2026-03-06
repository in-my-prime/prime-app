from rest_framework import permissions, viewsets

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import Loan, LoanRepayment
from .serializers import LoanRepaymentSerializer, LoanSerializer


def resolve_loan_group_id(loan_id):
    if not loan_id:
        return None
    return Loan.objects.filter(id=loan_id).values_list("group_id", flat=True).first()


class LoanViewSet(viewsets.ModelViewSet):
    queryset = Loan.objects.select_related("group", "borrower", "approved_by")
    serializer_class = LoanSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "borrower", "status"]
    ordering_fields = ["created_at", "principal", "due_date"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class LoanRepaymentViewSet(viewsets.ModelViewSet):
    queryset = LoanRepayment.objects.select_related("loan")
    serializer_class = LoanRepaymentSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["loan", "paid_on"]
    group_data_field = "loan"
    group_create_resolver = staticmethod(resolve_loan_group_id)
    object_group_path = "loan.group"
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
