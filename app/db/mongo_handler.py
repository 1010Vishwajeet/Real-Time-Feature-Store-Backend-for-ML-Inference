from pymongo import MongoClient
from datetime import datetime
from typing import Dict, Any, Optional


class MongoHandler:
    def __init__(self, uri: str, db_name: str, collection_name: str):
        self.client = MongoClient(uri)
        self.db = self.client[db_name]
        self.collection = self.db[collection_name]

    def insert_feature(self, key: str, feature_data: Dict[str, Any], ttl_seconds: Optional[int] = None):
        document = {
            "_id": key,
            "feature_data": feature_data,
            "created_at": datetime.utcnow()
        }
        if ttl_seconds:
            document["expireAt"] = datetime.utcnow() + timedelta(seconds=ttl_seconds)
        self.collection.replace_one({"_id": key}, document, upsert=True)

    def get_feature(self, key: str) -> Optional[Dict[str, Any]]:
        document = self.collection.find_one({"_id": key})
        return document["feature_data"] if document else None

    def delete_feature(self, key: str) -> bool:
        result = self.collection.delete_one({"_id": key})
        return result.deleted_count > 0

    def close(self):
        self.client.close()
