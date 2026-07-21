from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_get_tasks():
    response = client.get("/api/v1/tasks/")
    assert response.status_code == 200


def test_create_task():
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Pytest Task"},
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Pytest Task"


def test_get_invalid_task():
    response = client.get("/api/v1/tasks/999999")

    assert response.status_code == 404
