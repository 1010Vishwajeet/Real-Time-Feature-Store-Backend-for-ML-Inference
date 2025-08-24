
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from utils.db_handler import fetch_feature_data
from utils.cache_handler import get_from_cache, set_to_cache

app = FastAPI()

class FeatureRequest(BaseModel):
    entity_id: str
    features: List[str]
    timestamp: Optional[str] = None

@app.post("/get_features/")
async def get_features(req: FeatureRequest):
    cache_key = f"{req.entity_id}:{','.join(req.features)}:{req.timestamp}"
    cached_response = get_from_cache(cache_key)
    if cached_response:
        return {"source": "cache", "data": cached_response}

    try:
        data = fetch_feature_data(req.entity_id, req.features, req.timestamp)
        set_to_cache(cache_key, data)
        return {"source": "db", "data": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
