import pytest
from fastapi.testclient import TestClient

from user_backend.__main__ import app


USERS_URL = "/api/v1/users"


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def user_data():
    return {"name": "Ivan Ivanov", "age": 20, "male": True}


@pytest.fixture
def user_id(client, user_data):
    response = client.post(f"{USERS_URL}/", json=user_data)
    assert response.status_code == 201, response.text
    return response.json()


def test_create_user(client, user_data):
    response = client.post(f"{USERS_URL}/", json=user_data)

    assert response.status_code == 201, response.text
    assert type(response.json()) is int


def test_get_existing_user(client, user_id, user_data):
    response = client.get(f"{USERS_URL}/{user_id}")

    assert response.status_code == 200, response.text
    assert response.json() == {"id": user_id, **user_data}


def test_get_nonexistent_user(client):
    response = client.get(f"{USERS_URL}/-1")

    assert response.status_code == 404, response.text


def test_update_user_name(client, user_id, user_data):
    new_name = "Petr Petrov"
    response = client.put(f"{USERS_URL}/{user_id}", json={"name": new_name})

    assert response.status_code == 204, response.text

    response = client.get(f"{USERS_URL}/{user_id}")
    assert response.status_code == 200, response.text
    assert response.json() == {"id": user_id, **user_data, "name": new_name}


def test_delete_user(client, user_id):
    response = client.delete(USERS_URL, params={"user_id": user_id})

    assert response.status_code == 204, response.text

    response = client.get(f"{USERS_URL}/{user_id}")
    assert response.status_code == 404, response.text


def test_create_user_without_age(client):
    response = client.post(f"{USERS_URL}/", json={"name": "Ivan Ivanov"})

    assert response.status_code == 422, response.text