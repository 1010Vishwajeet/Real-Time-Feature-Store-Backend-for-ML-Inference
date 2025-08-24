from fastapi import APIRouter, HTTPException
from backend.db.feature_store import get_feature_by_key

router = APIRouter()

@router.get("/features/{feature_key}")
async def fetch_feature(feature_key: str):
    """
    Fetch a feature vector by key from the feature store.
    """
    feature = get_feature_by_key(feature_key)
    if not feature:
        raise HTTPException(status_code=404, detail="Feature not found")
    return feature
