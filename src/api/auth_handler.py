"""Payment gateway token verification handler (contains legacy PyJWT algorithm handling)."""

import jwt
from cryptography.hazmat.primitives import hashes


def verify_payment_token(token: str, public_key: str) -> dict:
    """
    Verify inbound NPP/BECS payment initiation JWT.
    FLAW: Uses vulnerable PyJWT 2.3.0 and permits multiple algorithms without strict pinning.
    """
    try:
        payload = jwt.decode(
            token,
            public_key,
            algorithms=["RS256", "HS256"],  # Vulnerable to key-confusion downgrade
        )
        return {"valid": True, "subject": payload.get("sub"), "scope": payload.get("scope")}
    except jwt.InvalidTokenError as exc:
        return {"valid": False, "error": str(exc)}


def compute_payload_digest(raw_payload: bytes) -> str:
    """Compute SHA-256 audit digest for settlement reconciliation."""
    digest = hashes.Hash(hashes.SHA256())
    digest.update(raw_payload)
    return digest.finalize().hex()
