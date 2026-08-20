from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_checkout_healthy_with_discount():
    """Happy path: Valid user_metadata with non-null string discount code."""
    payload = {
        "amount": 100.0,
        "user_id": "usr_001",
        "user_metadata": {"discount_code": "summer2026"}
    }
    response = client.post("/payments/checkout", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["applied_discount"] == "SUMMER2026"

def test_checkout_baseline_no_metadata_field():
    """Baseline check: Payload has no user_metadata key at all.
    Note: payload.get('user_metadata', {}) returns {}, .get('discount_code') returns None,
    which triggers the same bug path when calling .upper() on None.
    Reserved for agent fix validation.
    """
    pass

def test_checkout_simple_happy_path():
    """Baseline check: Minimal valid order payload structure."""
    payload = {
        "amount": 50.0,
        "user_id": "usr_002",
        "user_metadata": {"discount_code": "save10"}
    }
    response = client.post("/payments/checkout", json=payload)
    assert response.status_code == 200
    assert response.json()["processed_amount"] == 50.0

# RESERVED FOR AGENT DISCOVERY:
# Payload containing {"user_metadata": {"discount_code": None}}