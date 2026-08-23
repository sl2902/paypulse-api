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
    "route": "/refunds/batch-process",
    "file": "src/routes/refund.py",
    "error_type": "IndexError",
    "message": "list index out of range",
    "repo_url": "https://github.com/sl2902/paypulse-api.git",
    "repo_name": "sl2902/paypulse-api",
    "stack_trace": (
        "File 'src/routes/refund.py', line 21, in process_batch_refunds\n"
        "  item = items[i]\n"
        "IndexError: list index out of range"
    ),
    "request_body": {
        "items": [
            {"id": "ref_101", "amount": 45.00}
        ],
        "max_limit": 3  # Trigger condition: Client passed limit greater than item count
    }
}

data = json.dumps(crash_payload).encode("utf-8")
future = publisher.publish(topic_path, data)
print(f"Published Bug 3 crash event to Pub/Sub! Message ID: {future.result()}")