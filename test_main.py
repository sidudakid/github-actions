import pytest
from fastapi.testclient import TestClient

from main import app, teas, users

client = TestClient(app)

GREEN = {"id": 1, "name": "Green", "origin": "Ilam"}
BLACK = {"id": 2, "name": "Black", "origin": "Assam"}


@pytest.fixture(autouse=True)
def clear_data():
    """Start every test with empty lists."""
    teas.clear()
    users.clear()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "OK"}


def test_add_and_list_users():
    user = {"id": 1, "name": "Sita", "origin": "Nepal"}
    assert client.post("/users", json=user).json() == user
    assert client.get("/users").json() == [user]


def test_add_and_list_teas():
    assert client.post("/teas", json=GREEN).json() == GREEN
    assert client.get("/teas").json() == [GREEN]


def test_add_tea_with_missing_fields():
    response = client.post("/teas", json={"id": 1})
    assert response.status_code == 422


def test_update_tea():
    client.post("/teas", json=GREEN)
    updated = {**GREEN, "origin": "Darjeeling"}

    response = client.put("/teas/1", json=updated)

    assert response.status_code == 200
    assert response.json() == updated
    assert client.get("/teas").json() == [updated]


def test_update_missing_tea():
    assert client.put("/teas/99", json=GREEN).status_code == 404


def test_delete_removes_the_correct_tea():
    client.post("/teas", json=GREEN)
    client.post("/teas", json=BLACK)

    response = client.delete("/teas/2")

    assert response.status_code == 200
    assert response.json() == BLACK
    assert client.get("/teas").json() == [GREEN]


def test_delete_missing_tea():
    assert client.delete("/teas/99").status_code == 404
