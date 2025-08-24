import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_get_feature_success():
    response = client.get("/features?entity_id=123")
    assert response.status_code == 200
    assert "features" in response.json()

def test_get_feature_missing_id():
    response = client.get("/features")
    assert response.status_code == 422  # Missing required query parameter

def test_post_feature_data():
    data = {"entity_id": "123", "features": {"feature1": 0.5, "feature2": 1.2}}
    response = client.post("/features", json=data)
    assert response.status_code == 200 or response.status_code == 201
