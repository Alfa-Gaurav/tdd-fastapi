from fastapi.testclient import TestClient
from src.main import app


client = TestClient(app)


def test_get_todos_returns_empty_list_initially():
    response = client.get("/todos")
    assert response.status_code == 200
    assert response.json() == []


def test_create_todo():
    payload = {"title": "Buy Milk"}

    response = client.post("/todos", json=payload)

    assert response.status_code == 201

    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Buy Milk"

    list_response = client.get("/todos")
    assert list_response.json() == [{"id": 1, "title": "Buy Milk"}]
