import base64
import datetime as dt

import requests
from django.conf import settings


class MpesaClient:
    """Safaricom Daraja API scaffold for STK Push + callback reconciliation."""

    base_url = "https://sandbox.safaricom.co.ke"

    def _get_access_token(self):
        token_url = f"{self.base_url}/oauth/v1/generate?grant_type=client_credentials"
        response = requests.get(token_url, auth=(settings.MPESA_CONSUMER_KEY, settings.MPESA_CONSUMER_SECRET), timeout=15)
        response.raise_for_status()
        return response.json()["access_token"]

    def stk_push(self, phone_number, amount, account_reference, transaction_desc="Chama Contribution"):
        timestamp = dt.datetime.utcnow().strftime("%Y%m%d%H%M%S")
        password = base64.b64encode(f"{settings.MPESA_SHORTCODE}{settings.MPESA_PASSKEY}{timestamp}".encode("utf-8")).decode("utf-8")
        payload = {
            "BusinessShortCode": settings.MPESA_SHORTCODE,
            "Password": password,
            "Timestamp": timestamp,
            "TransactionType": "CustomerPayBillOnline",
            "Amount": int(amount),
            "PartyA": phone_number,
            "PartyB": settings.MPESA_SHORTCODE,
            "PhoneNumber": phone_number,
            "CallBackURL": settings.MPESA_CALLBACK_URL,
            "AccountReference": account_reference,
            "TransactionDesc": transaction_desc,
        }
        token = self._get_access_token()
        response = requests.post(
            f"{self.base_url}/mpesa/stkpush/v1/processrequest",
            headers={"Authorization": f"Bearer {token}"},
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        return response.json()
