from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter(prefix="/refunds", tags=["refunds"])

@router.post("/batch-process")
async def process_batch_refunds(payload: Dict[str, Any]):
    # Safe handling of `max_limit`.
    # Clamped to the actual length of items to prevent IndexError.
    
    items: List[Dict[str, Any]] = payload.get("items", [])
    
    # Unsafe assumption: trusts client-supplied `max_limit` without verifying `max_limit <= len(items)`
    max_limit = payload.get("max_limit", len(items))
    
    processed_total = 0.0
    
    # Iterates up to `max_limit`.
    for i in range(0, max_limit):
        if i >= len(items):
            max_limit = len(items)
            break
        item = items[i]
        processed_total += item.get("amount", 0.0)
        
    return {
        "status": "success",
        "processed_count": max_limit,
        "total_refunded": processed_total
    }