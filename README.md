# PayPulse API

Mock payments microservice built as the target repo for **AutoFixOps** — an autonomous agent that listens for production crash logs, reproduces the issue in an isolated sandbox, writes a fix, verifies it via tests, and opens a GitHub PR.

This repo intentionally contains three seeded bugs across three routes, each paired with a synthetic Pub/Sub crash-log trigger that reproduces the exact failure a production monitoring system would emit.

## Architecture

- **Framework:** FastAPI
- **Routes:** `/payments/checkout`, `/invoices/lookup`, `/refunds/batch-process`
- **Dependency management:** `uv`
- **Crash simulation:** Google Cloud Pub/Sub (topic: `paypulse-crash-logs`)
- **Config:** `pydantic-settings`, reading from `.env`

## Setup

### Prerequisites

- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/)
- A GCP project with the Pub/Sub API enabled and billing linked
- `gcloud` CLI authenticated (`gcloud auth application-default login`)

### Install dependencies

    uv sync

### Configure environment

Copy the example env file and fill in your values:

    cp .env.example .env

`.env` requires:

    PROJECT_ID=your-gcp-project-id
    TOPIC_ID=paypulse-crash-logs

### Create the Pub/Sub topic (one-time)

    gcloud pubsub topics create paypulse-crash-logs --project=YOUR_PROJECT_ID

### Run the service

    uv run uvicorn src.app:app --reload --port 8001

### Run the test suite

    uv run pytest

All baseline tests pass on the healthy code paths. Each bug's failure path is deliberately **not** covered by the baseline suite — that gap is reserved for the AutoFixOps agent to discover and patch.

## Seeded Bugs

| Bug | Route | File | Line | Error Type | Trigger Script |
|---|---|---|---|---|---|
| 1 — Null attribute access | `POST /payments/checkout` | `src/routes/payment.py` | 14 | `AttributeError` | `scripts/trigger_crash_payment.py` |
| 2 — Type mismatch | `POST /invoices/lookup` | `src/routes/invoice.py` | 21 | `TypeError` | `scripts/trigger_crash_invoice.py` |
| 3 — Boundary overflow (trusted client input) | `POST /refunds/batch-process` | `src/routes/refund.py` | 21 | `IndexError` | `scripts/trigger_crash_refund.py` |

### Reproducing a crash locally

With the service running (`uv run uvicorn src.app:app --reload --port 8001`), trigger any bug directly:

**Bug 1:**

    curl -X POST http://localhost:8001/payments/checkout \
      -H "Content-Type: application/json" \
      -d '{"amount": 150.00, "user_id": "usr_99X2", "user_metadata": {"discount_code": null}}'

**Bug 2:**

    curl -X POST http://localhost:8001/invoices/lookup \
      -H "Content-Type: application/json" \
      -d '{"invoice_id": "1000"}'

**Bug 3:**

    curl -X POST http://localhost:8001/refunds/batch-process \
      -H "Content-Type: application/json" \
      -d '{"items": [{"id": "ref_101", "amount": 45.00}], "max_limit": 3}'

### Publishing a synthetic crash event to Pub/Sub

Each trigger script publishes a structured crash payload (matching real captured tracebacks) to the configured topic:

    uv run scripts/trigger_crash_payment.py
    uv run scripts/trigger_crash_invoice.py
    uv run scripts/trigger_crash_refund.py

## Project Structure

    paypulse-api/
    ├── src/
    │   ├── app.py
    │   ├── config.py
    │   ├── routes/
    │   │   ├── payment.py
    │   │   ├── invoice.py
    │   │   └── refund.py
    │   └── utils.py
    ├── tests/
    │   ├── test_payment.py
    │   ├── test_invoice.py
    │   └── test_refund.py
    ├── scripts/
    │   ├── trigger_crash_payment.py
    │   ├── trigger_crash_invoice.py
    │   └── trigger_crash_refund.py
    ├── pyproject.toml
    ├── .env.example
    └── README.md