"""Webhook signature verification helper for inbound Recurso events."""

from __future__ import annotations

import hashlib
import hmac

WEBHOOK_SIGNATURE_HEADER = "X-Recurso-Signature"


def verify_webhook_signature(
    secret: str,
    payload: bytes | str,
    signature: str,
) -> bool:
    """Verify an inbound Recurso webhook ``X-Recurso-Signature`` header.

    Uses constant-time comparison against the lowercase hex HMAC-SHA256 digest
    of the raw request body. Returns ``False`` when ``secret`` or ``signature``
    is empty or not valid hex.
    """
    sig = signature.strip()
    if not secret or not sig:
        return False
    try:
        got = bytes.fromhex(sig)
    except ValueError:
        return False
    raw = payload.encode("utf-8") if isinstance(payload, str) else payload
    want = hmac.new(secret.encode("utf-8"), raw, hashlib.sha256).digest()
    return hmac.compare_digest(got, want)
