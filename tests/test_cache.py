
import pytest
from src.services.feature_store.ttl_cache import TTLCache
import time

@pytest.fixture
def cache():
    return TTLCache(ttl_seconds=1)

def test_cache_set_and_get(cache):
    cache.set("key1", "value1")
    assert cache.get("key1") == "value1"

def test_cache_expiry(cache):
    cache.set("key2", "value2")
    time.sleep(1.1)
    assert cache.get("key2") is None

def test_cache_override(cache):
    cache.set("key3", "value3")
    cache.set("key3", "value3_new")
    assert cache.get("key3") == "value3_new"
