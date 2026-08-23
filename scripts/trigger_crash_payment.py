import json
import time
from google.cloud import pubsub_v1

from src.config import settings

PROJECT_ID = settings.project_id
TOPIC_ID = settings.topic_id

publisher = pubsub_v1.PublisherClient()
topic_path = publisher.topic_path(PROJECT_ID, TOPIC_ID)

crash_payload = {
    "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ"),
    "service": "paypulse-api",
    "route": "/payments/checkout",
    "file": "src/routes/payment.py",
    "error_type": "AttributeError",
    "message": "'NoneType' object has no attribute 'upper'",
    "repo_url": "https://github.com/sl2902/paypulse-api.git",
    "repo_name": "sl2902/paypulse-api",
    "stack_trace": (
        "File 'src/routes/payment.py', line 14, in process_checkout\n"
        "  formatted_code = discount_code.upper()\n"
        "AttributeError: 'NoneType' object has no attribute 'upper'"
    ),
    "request_body": {
        "amount": 150.00,
        "user_id": "usr_99X2",
        "user_metadata": {
            "discount_code": None  #  Realistic trigger: User checked out without a discount code
        }
    }
}

data = json.dumps(crash_payload).encode("utf-8")
future = publisher.publish(topic_path, data)
print(f"Published crash event to Pub/Sub! Message ID: {future.result()}")