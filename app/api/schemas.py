
from pydantic import BaseModel
from typing import Dict, Any

class FeatureRequest(BaseModel):
    key: str

class FeatureResponse(BaseModel):
    features: Dict[str, Any]
    source: str
    ttl: int
