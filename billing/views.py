from rest_framework import permissions, viewsets

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import GroupSubscription, Invoice, SubscriptionPlan
from .serializers import GroupSubscriptionSerializer, InvoiceSerializer, SubscriptionPlanSerializer


def resolve_invoice_group_id(subscription_id):
    if not subscription_id:
        return None
    return GroupSubscription.objects.filter(id=subscription_id).values_list("group_id", flat=True).first()


class SubscriptionPlanViewSet(viewsets.ModelViewSet):
    queryset = SubscriptionPlan.objects.all()
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [permissions.IsAdminUser]
    filterset_fields = ["tier"]


class GroupSubscriptionViewSet(viewsets.ModelViewSet):
    queryset = GroupSubscription.objects.select_related("group", "plan")
    serializer_class = GroupSubscriptionSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "status", "plan"]
    write_roles = {Membership.Role.ADMIN}
    object_group_path = "group"


class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related("subscription", "payment")
    serializer_class = InvoiceSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["subscription", "status"]
    group_data_field = "subscription"
    group_create_resolver = staticmethod(resolve_invoice_group_id)
    object_group_path = "subscription.group"
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
