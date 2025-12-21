import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture(scope="module")
def client():
    """Return a TestClient instance for the FastAPI app."""
    return TestClient(app)


@pytest.mark.api
def test_health_endpoint_returns_ok(client):
    resp = client.get("/health")

    assert resp.status_code == 200
    body = resp.json()

    assert body.get("status") == "ok"
    assert isinstance(body, dict)


@pytest.mark.api
def test_generate_user_data_valid_request(client):
    payload = {"dataset_type": "user", "count": 3}
    resp = client.post("/generate", json=payload)

    assert resp.status_code == 200
    body = resp.json()

    # Validate response structure
    assert body.get("dataset_type") == "user"
    assert body.get("count") == 3
    assert isinstance(body.get("data"), list)
    assert len(body["data"]) == 3

    # Validate fields inside first item
    first = body["data"][0]
    expected_keys = {"id", "name", "email"}

    assert expected_keys.issubset(first.keys())


@pytest.mark.api
def test_generate_order_data_valid_request(client):
    payload = {"dataset_type": "order", "count": 2}
    resp = client.post("/generate", json=payload)

    assert resp.status_code == 200
    body = resp.json()

    assert body.get("dataset_type") == "order"
    assert body.get("count") == 2
    assert isinstance(body.get("data"), list)
    assert len(body["data"]) == 2

    first = body["data"][0]
    expected_keys = {"id", "user_id", "amount"}

    assert expected_keys.issubset(first.keys())


@pytest.mark.api
def test_invalid_dataset_type_returns_422(client):
    payload = {"dataset_type": "unknown", "count": 1}
    resp = client.post("/generate", json=payload)

    assert resp.status_code == 422
    body = resp.json()

    assert "detail" in body
    assert isinstance(body["detail"], list)
    assert "user" in body["detail"][0]["msg"]
    assert "order" in body["detail"][0]["msg"]
