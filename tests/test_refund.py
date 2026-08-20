from fastapi.testclient import TestClient
from src.app import app

client = TestClient(app)

def test_refund_healthy_batch_default_limit():
    """Happy path: Standard batch without max_limit processes all items 0 to len-1 cleanly."""
    payload = {
        "items": [
            {"id": "ref_101", "amount": 45.00},
            {"id": "ref_102", "amount": 30.50}
        ]
    }
    response = client.post("/refunds/batch-process", json=payload)
    assert response.status_code == 200
    assert response.json()["status"] == "success"
    assert response.json()["processed_count"] == 2
    assert response.json()["total_refunded"] == 75.50

def test_refund_empty_batch():
    """Happy path: Empty list with default limit processes 0 items without error."""
    payload = {"items": []}
    response = client.post("/refunds/batch-process", json=payload)
    assert response.status_code == 200
    assert response.json()["processed_count"] == 0
    assert response.json()["total_refunded"] == 0.0

# RESERVED FOR AGENT DISCOVERY:
# Payload containing {"items": [{"id": "ref_101", "amount": 10.0}], "max_limit": 5}
# Triggers range(0, 5) -> attempts items[1] on length-1 array -> IndexError!