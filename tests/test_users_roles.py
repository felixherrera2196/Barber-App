"""Tests for user and role API endpoints using an in-memory MongoDB."""

from fastapi.testclient import TestClient
from mongomock import MongoClient as MockMongoClient

from app import database
from app.main import app


# Use an in-memory MongoDB instance for tests
database.db = MockMongoClient().barber

client = TestClient(app)


def test_create_and_list_roles():
    response = client.post("/roles/", json={"name": "admin"})
    assert response.status_code == 200
    assert response.json()["name"] == "admin"

    response = client.get("/roles/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["name"] == "admin"


def test_create_and_list_users():
    # First, create a role to associate with the user
    role_resp = client.post("/roles/", json={"name": "user"})
    role_id = role_resp.json()["id"]

    response = client.post(
        "/users/",
        json={"username": "alice", "email": "alice@example.com", "role_id": role_id},
    )
    assert response.status_code == 200
    assert response.json()["username"] == "alice"

    response = client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 1
    assert data[0]["username"] == "alice"

