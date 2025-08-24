import time
from typing import Any, Dict

class TTLCache:
    def __init__(self, ttl_seconds: int):
        self.ttl = ttl_seconds
        self.cache: Dict[Any, Any] = {}
        self.expiry: Dict[Any, float] = {}

    def set(self, key: Any, value: Any):
        self.cache[key] = value
        self.expiry[key] = time.time() + self.ttl

    def get(self, key: Any):
        if key in self.expiry and time.time() < self.expiry[key]:
            return self.cache.get(key)
        else:
            self.cache.pop(key, None)
            self.expiry.pop(key, None)
            return None

    def delete(self, key: Any):
        self.cache.pop(key, None)
        self.expiry.pop(key, None)

    def clear(self):
        self.cache.clear()
        self.expiry.clear()
