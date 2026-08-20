from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_invoice_lookup_healthy_integer_id():
    """Happy path: Lookup with a valid integer invoice ID."""
    payload = {"invoice_id": 1000}
    response = client.post("/invoices/lookup", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["details"]["client"] == "Acme Corp"

def test_invoice_lookup_nonexistent_integer_id():
    """Non-existent integer ID returns None for details without crashing."""
    payload = {"invoice_id": 9999}
    response = client.post("/invoices/lookup", json=payload)
    assert response.status_code == 200
    assert response.json()["details"] is None

def test_invoice_lookup_secondary_integer_id():
    """Happy path: Lookup second valid invoice entry."""
    payload = {"invoice_id": 1001}
    response = client.post("/invoices/lookup", json=payload)
    assert response.status_code == 200
    assert response.json()["details"]["amount"] == 850.50

# RESERVED FOR AGENT DISCOVERY:
# Payload containing {"invoice_id": "1000"} (String ID triggering TypeError on addition)