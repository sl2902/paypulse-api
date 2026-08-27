from fastapi import APIRouter
from typing import Dict, Any, List

router = APIRouter(prefix="/refunds", tags=["refunds"])

@router.post("/batch-process")
async def process_batch_refunds(payload: Dict[str, Any]):
    items: List[Dict[str, Any]] = payload.get("items", [])
    
    max_limit = payload.get("max_limit", len(items))
    
    processed_total = 0.0
    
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
