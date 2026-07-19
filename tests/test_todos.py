from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_create_todo():
    response = client.post("/todos/", json={"title": "Test todo"})

    assert response.status_code == 200

    data = response.json()

    assert data["title"] == "Test todo"
    assert data["completed"] is False


def test_get_todos():
    response = client.get("/todos/")

    assert response.status_code == 200

    assert isinstance(response.json(), list)
