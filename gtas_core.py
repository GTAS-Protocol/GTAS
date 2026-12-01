from __future__ import annotations

import hashlib
import hmac
import json


def anchor_payload(payload: str, origin_domain: str) -> str:
    """Bind a payload deterministically to an execution domain."""
    if not origin_domain:
        raise ValueError("origin_domain must be non-empty.")
    encoded = json.dumps(
        {"domain": origin_domain, "payload": payload},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()


def verify_context(payload: str, expected_domain: str, received_hash: str) -> bool:
    """Verify that a payload's seal matches expected_domain in constant time."""
    if not expected_domain or not received_hash:
        return False
    computed = anchor_payload(payload, expected_domain)
    return hmac.compare_digest(computed, received_hash)