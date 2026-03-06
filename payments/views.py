import json
from datetime import datetime

from django.utils.timezone import make_aware
from rest_framework import permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from groups.models import Membership
from groups.permissions import GroupRolePermission

from .models import MpesaCallbackLog, PaymentRequest, PaymentTransaction
from .serializers import MpesaCallbackLogSerializer, PaymentRequestSerializer, PaymentTransactionSerializer
from .services import MpesaClient


class PaymentRequestViewSet(viewsets.ModelViewSet):
    queryset = PaymentRequest.objects.select_related("group", "member")
    serializer_class = PaymentRequestSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "member", "status"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"

    @action(detail=True, methods=["post"], url_path="stk-push")
    def stk_push(self, request, pk=None):
        payment_request = self.get_object()
        response = MpesaClient().stk_push(
            phone_number=payment_request.phone_number,
            amount=payment_request.amount,
            account_reference=payment_request.account_reference,
        )
        payment_request.checkout_request_id = response.get("CheckoutRequestID", "")
        payment_request.status = PaymentRequest.Status.ACCEPTED if response.get("ResponseCode") == "0" else PaymentRequest.Status.FAILED
        payment_request.response_payload = json.dumps(response)
        payment_request.save(update_fields=["checkout_request_id", "status", "response_payload", "updated_at"])
        return Response({"request_id": str(payment_request.id), "mpesa": response}, status=status.HTTP_200_OK)


class PaymentTransactionViewSet(viewsets.ModelViewSet):
    queryset = PaymentTransaction.objects.select_related("group", "member", "request")
    serializer_class = PaymentTransactionSerializer
    permission_classes = [permissions.IsAuthenticated, GroupRolePermission]
    filterset_fields = ["group", "member", "status", "reconciled"]
    write_roles = {Membership.Role.ADMIN, Membership.Role.TREASURER}
    object_group_path = "group"


class MpesaCallbackViewSet(viewsets.ModelViewSet):
    queryset = MpesaCallbackLog.objects.all()
    serializer_class = MpesaCallbackLogSerializer
    permission_classes = [permissions.AllowAny]
    http_method_names = ["post", "get", "head", "options"]

    def create(self, request, *args, **kwargs):
        payload = request.data
        stk_callback = payload.get("Body", {}).get("stkCallback", {})
        checkout_request_id = stk_callback.get("CheckoutRequestID", "")
        result_code = int(stk_callback.get("ResultCode", -1))
        MpesaCallbackLog.objects.create(
            payload=json.dumps(payload),
            checkout_request_id=checkout_request_id,
            result_code=result_code,
        )
        payment_request = PaymentRequest.objects.filter(checkout_request_id=checkout_request_id).first()
        if payment_request and result_code == 0:
            metadata = {x["Name"]: x.get("Value") for x in stk_callback.get("CallbackMetadata", {}).get("Item", []) if "Name" in x}
            receipt = str(metadata.get("MpesaReceiptNumber", f"MPESA-{checkout_request_id}"))
            paid_date = metadata.get("TransactionDate")
            trx_date = datetime.strptime(str(paid_date), "%Y%m%d%H%M%S") if paid_date else datetime.utcnow()
            PaymentTransaction.objects.get_or_create(
                external_reference=receipt,
                defaults={
                    "group": payment_request.group,
                    "member": payment_request.member,
                    "request": payment_request,
                    "amount": metadata.get("Amount", payment_request.amount),
                    "transaction_date": make_aware(trx_date),
                    "status": PaymentTransaction.Status.SUCCESS,
                    "reconciled": True,
                },
            )
            payment_request.status = PaymentRequest.Status.ACCEPTED
            payment_request.save(update_fields=["status", "updated_at"])
        return Response({"ResultCode": 0, "ResultDesc": "Accepted"})
