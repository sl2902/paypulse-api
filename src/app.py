"""FastAPI application for Paypulse-AI.

Entry point: uvicorn src.app:app
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.routes.payment import router as process_checkout # noqa: E402
from src.routes.invoice import router as lookup_invoice # noqa: E402
from src.routes.refund import router as process_refund # noqa: E402
from src.config import settings

app = FastAPI(
    title="paypulse-api",
    description="Mock payment processing API for Paypulse-AI",
    version="0.1.0",
)

# CORS — controlled by CORS_ALLOWED_ORIGINS env var.
# Default "*" is permissive for local dev; in production set to the
# actual frontend origin.
# Multiple origins can be comma-separated.
_origins = [o.strip() for o in settings.cors_allowed_origins.split(",")]
app.add_middleware(
    CORSMiddleware,
    allow_origins=_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(process_checkout)
app.include_router(lookup_invoice)
app.include_router(process_refund)