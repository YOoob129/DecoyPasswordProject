
import os
import httpx
from fastapi.testclient import TestClient

from src.honeychecker.api import app

client = TestClient(app)

API_KEY = os.getenv("HONEY_CHECKER_API_KEY")


def test_health_endpoint_is_public():
    response = client.get("/health")
    assert response.status_code == 200


def test_register_without_api_key_is_rejected():
    response = client.post(
        "/register-index",
        json={"user_id": 999, "genuine_index": 0}
    )
    assert response.status_code == 401


def test_check_without_api_key_is_rejected():
    response = client.post(
        "/check-index",
        json={"user_id": 999, "submitted_index": 0}
    )
    assert response.status_code == 401


def test_register_with_invalid_api_key_is_rejected():
    response = client.post(
        "/register-index",
        json={"user_id": 999, "genuine_index": 0},
        headers={"X-API-Key": "incorrect-key"}
    )
    assert response.status_code == 401


def test_register_with_valid_api_key_succeeds():
    response = client.post(
        "/register-index",
        json={"user_id": 999, "genuine_index": 0},
        headers={"X-API-Key": API_KEY}
    )
    assert response.status_code == 200
    assert response.json()["result"] == "REGISTERED"
