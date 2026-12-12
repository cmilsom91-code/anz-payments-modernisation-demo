"""Baseline smoke tests prior to Factory Droid refactoring and CVE patching."""

from src.api.auth_handler import compute_payload_digest


def test_compute_payload_digest():
    result = compute_payload_digest(b"ANZ-NPP-TX-1001")
    assert len(result) == 64
    assert isinstance(result, str)
