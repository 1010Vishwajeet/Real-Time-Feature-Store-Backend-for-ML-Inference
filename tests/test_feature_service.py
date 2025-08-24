
import pytest
from fastapi.testclient import TestClient
from api.main import app
from core.feature_service import FeatureService

client = TestClient(app)
fs = FeatureService()

def test_get_feature():
    user_id = "user_456"
    feature = fs.get_feature(user_id)
    assert isinstance(feature, dict)
    assert "feature_1" in feature

def test_cache_behavior():
    user_id = "user_789"
    first_fetch = fs.get_feature(user_id)
    second_fetch = fs.get_feature(user_id)
    assert first_fetch == second_fetch

def test_invalid_user():
    user_id = ""
    with pytest.raises(ValueError):
        fs.get_feature(user_id)
