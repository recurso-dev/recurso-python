import hashlib
import hmac

from recurso import WEBHOOK_SIGNATURE_HEADER, verify_webhook_signature


def _sign(secret: str, payload: bytes) -> str:
    return hmac.new(secret.encode("utf-8"), payload, hashlib.sha256).hexdigest()


def test_header_constant() -> None:
    assert WEBHOOK_SIGNATURE_HEADER == "X-Recurso-Signature"


def test_verify_webhook_signature_valid() -> None:
    secret = "whsec_test_123"
    payload = b'{"id":"evt_1","type":"invoice.paid"}'
    sig = _sign(secret, payload)

    assert verify_webhook_signature(secret, payload, sig) is True
    assert verify_webhook_signature(secret, payload.decode("utf-8"), sig) is True
    assert verify_webhook_signature(secret, payload, sig.upper()) is True


def test_verify_webhook_signature_invalid() -> None:
    secret = "whsec_test_123"
    payload = b'{"id":"evt_1","type":"invoice.paid"}'
    sig = _sign(secret, payload)

    assert verify_webhook_signature(secret, b'{"id":"evt_2"}', sig) is False
    assert verify_webhook_signature("wrong_secret", payload, sig) is False
    assert verify_webhook_signature("", payload, sig) is False
    assert verify_webhook_signature(secret, payload, "") is False
    assert verify_webhook_signature(secret, payload, "not-hex") is False
