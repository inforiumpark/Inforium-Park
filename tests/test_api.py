
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["application"] == "INDIAN MARKET AI"


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_market_status_endpoint():
    response = client.get("/market/status")
    assert response.status_code == 200
    data = response.json()

    assert data["nse"] == "awaiting_authorised_feed"
    assert data["bse"] == "awaiting_authorised_feed"
    assert data["gift_nifty"] == "awaiting_authorised_feed"
