from fastapi import APIRouter, HTTPException
from typing import Optional, Dict, Any

router = APIRouter(prefix="/payments", tags=["payments"])

@router.post("/checkout")
async def process_checkout(payload: Dict[str, Any]):
    metadata = payload.get("user_metadata", {})

    discount_code = metadata.get("discount_code")
    formatted_code = discount_code.upper() if discount_code is not None else None
    
    return {
        "status": "success",
        "processed_amount": payload.get("amount", 0),
        "applied_discount": formatted_code
    }
