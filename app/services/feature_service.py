
from fastapi import HTTPException
from .schemas import FeatureRequest, FeatureResponse
from .database import get_postgres_feature, get_mongo_feature

async def get_feature_data(request: FeatureRequest) -> FeatureResponse:
    try:
        postgres_data = get_postgres_feature(request.feature_name, request.user_id)
        if postgres_data:
            return FeatureResponse(source="postgres", data=postgres_data)
        
        mongo_data = get_mongo_feature(request.feature_name, request.user_id)
        if mongo_data:
            return FeatureResponse(source="mongo", data=mongo_data)
        
        raise HTTPException(status_code=404, detail="Feature data not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
