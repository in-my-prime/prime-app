import importlib.util
import unittest

from django.contrib.auth import get_user_model
from django.test import TestCase

from groups.models import ChamaGroup, Membership

DRF_AVAILABLE = importlib.util.find_spec("rest_framework") is not None

if DRF_AVAILABLE:
    from rest_framework.test import APIClient

from loans.models import Loan


@unittest.skipUnless(DRF_AVAILABLE, "DRF not installed in this environment.")
class GroupRBACAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        user_model = get_user_model()
        self.admin_user = user_model.objects.create_user(
            username="rbac_admin",
            password="Admin123!",
            phone_number="+254711000001",
        )
        self.treasurer_user = user_model.objects.create_user(
            username="rbac_treasurer",
            password="Admin123!",
            phone_number="+254711000002",
        )
        self.member_user = user_model.objects.create_user(
            username="rbac_member",
            password="Admin123!",
            phone_number="+254711000003",
        )
        self.group = ChamaGroup.objects.create(name="RBAC Group", created_by=self.admin_user)
        self.admin_membership = Membership.objects.create(group=self.group, user=self.admin_user, role=Membership.Role.ADMIN)
        self.treas_membership = Membership.objects.create(group=self.group, user=self.treasurer_user, role=Membership.Role.TREASURER)
        self.member_membership = Membership.objects.create(group=self.group, user=self.member_user, role=Membership.Role.MEMBER)

    def test_member_cannot_create_membership(self):
        self.client.force_authenticate(user=self.member_user)
        payload = {"group": str(self.group.id), "user": str(self.member_user.id), "role": Membership.Role.MEMBER}
        response = self.client.post("/api/groups/memberships/", payload, format="json")
        self.assertEqual(response.status_code, 403)

    def test_treasurer_can_create_contribution(self):
        self.client.force_authenticate(user=self.treasurer_user)
        payload = {
            "group": str(self.group.id),
            "member": str(self.treas_membership.id),
            "amount": "5000.00",
            "contribution_month": "2026-03-01",
            "source": "MANUAL",
        }
        response = self.client.post("/api/contributions/items/", payload, format="json")
        self.assertEqual(response.status_code, 201)

    def test_member_cannot_delete_loan(self):
        loan = Loan.objects.create(group=self.group, borrower=self.member_membership, principal="10000.00", interest_rate="10.00")
        self.client.force_authenticate(user=self.member_user)
        response = self.client.delete(f"/api/loans/items/{loan.id}/")
        self.assertEqual(response.status_code, 403)
