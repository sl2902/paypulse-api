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
    "route": "/invoices/lookup",
    "file": "src/routes/invoice.py",
    "error_type": "TypeError",
    "message": "can only concatenate str (not \"int\") to str",
    "repo_url": "https://github.com/sl2902/paypulse-api.git",
    "repo_name": "sl2902/paypulse-api", 
    "stack_trace": (
        "File 'src/routes/invoice.py', line 19, in lookup_invoice\n"
        "  calculated_batch_id = raw_id + 1000\n"
        "TypeError: can only concatenate str (not \"int\") to str"
    ),
    "request_body": {
        "invoice_id": "1000"  # Trigger condition: String passed instead of Integer
    }
}

data = json.dumps(crash_payload).encode("utf-8")
future = publisher.publish(topic_path, data)
print(f"Published Bug 2 crash event to Pub/Sub! Message ID: {future.result()}")