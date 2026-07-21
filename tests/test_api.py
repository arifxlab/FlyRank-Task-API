from fastapi.testclient import TestClient


def test_root(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200


def test_get_tasks(client: TestClient):
    response = client.get("/api/v1/tasks/")
    assert response.status_code == 200


def test_create_task(client: TestClient):
    response = client.post(
        "/api/v1/tasks/",
        json={"title": "Pytest Task"},
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Pytest Task"


def test_get_invalid_task(client: TestClient):
    response = client.get("/api/v1/tasks/999999")
    assert response.status_code == 404
