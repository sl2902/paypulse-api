from fastapi import APIRouter, HTTPException
from typing import Optional, Dict, Any

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/checkout")
async def process_checkout(payload: Dict[str, Any]):
   # BUG 1: Assumes 'discount_code' is always a valid string when 'user_metadata' is provided.
    # Crashes when a customer checks out without a discount code (discount_code is None/omitted).
    metadata = payload.get("user_metadata", {})

    # Unsafe assumption: calling string methods directly on a potential None value
    discount_code = metadata.get("discount_code")
    formatted_code = discount_code.upper() if discount_code else None  # FAILS HERE: AttributeError when discount_code is None
    
    return {
        "status": "success",
        "processed_amount": payload.get("amount", 0),
        "applied_discount": formatted_code
    }