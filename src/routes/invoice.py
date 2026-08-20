from fastapi import APIRouter
from typing import Dict, Any

router = APIRouter(prefix="/invoices", tags=["invoices"])

# Simulated internal enterprise invoice ledger (strictly indexed by integer IDs)
INVOICE_DB: Dict[int, Dict[str, Any]] = {
    1001: {"status": "PAID", "amount": 1250.00, "client": "Acme Corp"},
    1002: {"status": "UNPAID", "amount": 850.50, "client": "Stark Industries"},
}

@router.post("/lookup")
async def lookup_invoice(payload: Dict[str, Any]):
    # BUG 2: Unsafely passes raw `invoice_id` string directly into a strict integer operation.
    # TypeError: can only concatenate str (not "int") to str
    
    raw_id = payload.get("invoice_id")
    
    # Internal business rule: calculate penalty offset on numerical ID
    # Unsafe operation: Attempts direct arithmetic with raw string ID from payload
    calculated_batch_id = raw_id + 1  # FAILS HERE: TypeError when raw_id is string ("1001")
    
    invoice = INVOICE_DB.get(calculated_batch_id)
    
    return {
        "status": "success",
        "invoice_id": raw_id,
        "details": invoice
    }