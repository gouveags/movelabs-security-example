import pytest


def test_login_success(client):
    response = client.post(
        "/auth/login", json={"username": "johndoe", "password": "secret"}
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_invalid_credentials(client):
    response = client.post(
        "/auth/login", json={"username": "johndoe", "password": "wrong"}
    )
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]


def test_login_nonexistent_user(client):
    response = client.post(
        "/auth/login", json={"username": "nonexistent", "password": "secret"}
    )
    assert response.status_code == 401


def test_register_new_user(client):
    response = client.post(
        "/auth/register",
        json={
            "username": "newuser",
            "email": "newuser@example.com",
            "full_name": "New User",
            "password": "password123",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["username"] == "newuser"
    assert data["email"] == "newuser@example.com"
    assert "password" not in data


def test_register_duplicate_username(client):
    user_data = {
        "username": "johndoe",
        "email": "another@example.com",
        "full_name": "Another User",
        "password": "password123",
    }
    response = client.post("/auth/register", json=user_data)
    assert response.status_code == 400
    assert "already exists" in response.json()["detail"]


def test_get_current_user(authenticated_client):
    response = authenticated_client.get("/auth/me")
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "johndoe"
    assert data["email"] == "johndoe@example.com"
    assert "password" not in data


def test_get_current_user_no_token(client):
    response = client.get("/auth/me")
    assert response.status_code == 403


def test_get_current_user_invalid_token(client):
    client.headers.update({"Authorization": "Bearer invalid_token"})
    response = client.get("/auth/me")
    assert response.status_code == 401
