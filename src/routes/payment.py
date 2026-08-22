from fastapi import APIRouter, HTTPException
from typing import Optional, Dict, Any

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/checkout")
async def process_checkout(payload: Dict[str, Any]):
    # Safely retrieve user_metadata, defaulting to an empty dictionary if missing or null.
    metadata = payload.get("user_metadata") or {}

    # Safely get and format discount_code if it is present and is a string.
    discount_code = metadata.get("discount_code")
    formatted_code = discount_code.upper() if isinstance(discount_code, str) else None
    
    return {
        "status": "success",
        "processed_amount": payload.get("amount", 0),
        "applied_discount": formatted_code
    }
