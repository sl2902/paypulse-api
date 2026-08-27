from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter(prefix="/refunds", tags=["refunds"])

@router.post("/batch-process")
async def process_batch_refunds(payload: Dict[str, Any]):
    # BUG 3: Off-by-one / boundary overflow when trusting client-supplied `max_limit`.
    # Healthy when `max_limit` is omitted (defaults to len(items)).
    # Crashes with IndexError when `max_limit` exceeds the actual length of `items`.
    
    items: List[Dict[str, Any]] = payload.get("items", [])
    
    # Unsafe assumption: trusts client-supplied `max_limit` without verifying `max_limit <= len(items)`
    max_limit = payload.get("max_limit", len(items))
    
    processed_total = 0.0
    
    # Iterates up to `max_limit`. If max_limit > len(items), causes IndexError on items[i]
    for i in range(0, max_limit):  # FAILS HERE when max_limit > len(items)
        if i >= len(items):
            from fastapi import HTTPException
            raise HTTPException(status_code=400, detail="max_limit cannot exceed the number of items")
        item = items[i]
        processed_total += item.get("amount", 0.0)
        
    return {
        "status": "success",
        "processed_count": max_limit,
        "total_refunded": processed_total
    }