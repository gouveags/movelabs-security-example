import requests

BASE_URL = "http://localhost:8000"


def example_usage():
    print("=" * 60)
    print("MoveLabs Security Example - API Usage Demonstration")
    print("=" * 60)

    print("\n1. Accessing public root endpoint (no auth required)")
    response = requests.get(f"{BASE_URL}/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")

    print("\n2. Registering a new user")
    new_user = {
        "username": "alice",
        "email": "alice@example.com",
        "full_name": "Alice Smith",
        "password": "secure_password_123",
    }
    response = requests.post(f"{BASE_URL}/auth/register", json=new_user)
    print(f"   Status: {response.status_code}")
    if response.status_code == 201:
        print(f"   User created: {response.json()}")
    else:
        print(f"   Error: {response.json()}")

    print("\n3. Logging in to get access token")
    login_data = {"username": "johndoe", "password": "secret"}
    response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
    print(f"   Status: {response.status_code}")

    if response.status_code != 200:
        print(f"   Login failed: {response.json()}")
        return

    token_data = response.json()
    access_token = token_data["access_token"]
    print(f"   Access token received: {access_token[:30]}...")

    print("\n4. Attempting to access protected endpoint WITHOUT token")
    response = requests.get(f"{BASE_URL}/study-resources/")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")

    print("\n5. Accessing protected endpoint WITH valid token")
    headers = {"Authorization": f"Bearer {access_token}"}
    response = requests.get(f"{BASE_URL}/study-resources/", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Total resources: {data['total_resources']}")
        print(f"   First resource: {data['resources'][0]['title']}")

    print("\n6. Getting user profile with token")
    response = requests.get(f"{BASE_URL}/auth/me", headers=headers)
    print(f"   Status: {response.status_code}")
    print(f"   User info: {response.json()}")

    print("\n7. Filtering resources by level")
    response = requests.get(
        f"{BASE_URL}/study-resources/by-level/beginner", headers=headers
    )
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"   Beginner resources: {data['total_resources']}")

    print("\n8. Getting specific resource by ID")
    response = requests.get(f"{BASE_URL}/study-resources/1", headers=headers)
    print(f"   Status: {response.status_code}")
    if response.status_code == 200:
        resource = response.json()
        print(f"   Title: {resource['title']}")
        print(f"   Level: {resource['level']}")
        print(f"   Summary: {resource['summary'][:80]}...")

    print("\n" + "=" * 60)
    print("Demonstration complete!")
    print("=" * 60)


if __name__ == "__main__":
    try:
        example_usage()
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API server.")
        print("Make sure the server is running with: uv run start")
