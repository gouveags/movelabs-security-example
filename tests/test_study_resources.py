def test_get_all_resources_without_auth(client):
    response = client.get("/study-resources/")
    assert response.status_code == 403


def test_get_all_resources_with_auth(authenticated_client):
    response = authenticated_client.get("/study-resources/")
    assert response.status_code == 200
    data = response.json()
    assert "resources" in data
    assert "total_resources" in data
    assert data["total_resources"] > 0
    assert len(data["resources"]) == data["total_resources"]


def test_get_resource_by_id(authenticated_client):
    response = authenticated_client.get("/study-resources/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
    assert "level" in data
    assert "category" in data
    assert "summary" in data
    assert "url" in data


def test_get_nonexistent_resource(authenticated_client):
    response = authenticated_client.get("/study-resources/9999")
    assert response.status_code == 404


def test_filter_by_level_beginner(authenticated_client):
    response = authenticated_client.get("/study-resources/by-level/beginner")
    assert response.status_code == 200
    data = response.json()
    assert all(r["level"] == "beginner" for r in data["resources"])


def test_filter_by_level_intermediate(authenticated_client):
    response = authenticated_client.get("/study-resources/by-level/intermediate")
    assert response.status_code == 200
    data = response.json()
    assert all(r["level"] == "intermediate" for r in data["resources"])


def test_filter_by_level_advanced(authenticated_client):
    response = authenticated_client.get("/study-resources/by-level/advanced")
    assert response.status_code == 200
    data = response.json()
    assert all(r["level"] == "advanced" for r in data["resources"])


def test_filter_by_level_expert(authenticated_client):
    response = authenticated_client.get("/study-resources/by-level/expert")
    assert response.status_code == 200
    data = response.json()
    assert all(r["level"] == "expert" for r in data["resources"])


def test_resources_ordered_correctly(authenticated_client):
    response = authenticated_client.get("/study-resources/")
    assert response.status_code == 200
    data = response.json()
    orders = [r["order"] for r in data["resources"]]
    assert orders == sorted(orders)
