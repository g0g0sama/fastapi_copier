from fastapi.testclient import TestClient

from app.main import app


def test_health():
    # Used without "with", so the lifespan and external services are not started.
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
