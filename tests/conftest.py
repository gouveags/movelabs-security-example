import pytest
from fastapi.testclient import TestClient

from movelabs_security_example.app import app


@pytest.fixture
def client():
    return TestClient(app)


@pytest.fixture
def authenticated_client(client):
    login_response = client.post(
        "/auth/login", json={"username": "johndoe", "password": "secret"}
    )
    token = login_response.json()["access_token"]
    client.headers.update({"Authorization": f"Bearer {token}"})
    return client
