import base64
import hashlib
import os

from django.db import models

try:
    from cryptography.fernet import Fernet, InvalidToken
except Exception:  # pragma: no cover
    Fernet = None
    InvalidToken = Exception


def _build_fernet() -> Fernet | None:
    if Fernet is None:
        return None
    raw = os.getenv("FIELD_ENCRYPTION_KEY", "")
    if not raw:
        return None
    key = base64.urlsafe_b64encode(hashlib.sha256(raw.encode("utf-8")).digest())
    return Fernet(key)


class EncryptedTextField(models.TextField):
    """Application-level encryption for sensitive text payloads."""

    def from_db_value(self, value, expression, connection):
        return self.to_python(value)

    def to_python(self, value):
        if not value or not isinstance(value, str):
            return value
        fernet = _build_fernet()
        if fernet is None:
            return value
        try:
            return fernet.decrypt(value.encode("utf-8")).decode("utf-8")
        except InvalidToken:
            return value

    def get_prep_value(self, value):
        value = super().get_prep_value(value)
        if not value:
            return value
        fernet = _build_fernet()
        if fernet is None:
            return value
        return fernet.encrypt(str(value).encode("utf-8")).decode("utf-8")
