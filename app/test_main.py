
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_openapi_schema():
    response = client.get("/openapi.json")

    assert response.status_code == 200
    assert "/health" in response.json()["paths"]
    assert "/tasks" in response.json()["paths"]


def test_invalid_task():
    response = client.post(
        "/tasks",
        json={"wrong_field": "Test"}
    )

    assert response.status_code == 422

