import os
import requests

BASE_URL = os.getenv(
    "API_BASE_URL",
    "https://jsonplaceholder.typicode.com"
)

def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200


def test_get_post_has_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    body = response.json()

    assert body["id"] == 1
    assert "title" in body
    assert "body" in body

def test_create_post():
    payload = {
        "title": "Test Post",
        "body": "Created by autotest",
        "userId": 1
    }

    response = requests.post(
        f"{BASE_URL}/posts",
        json=payload,
        timeout=10
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Test Post"
    assert "id" in data

    import pytest

@pytest.mark.parametrize("post_id, expected_status", [
    (1, 200),
    (50, 200),
    (999, 404),
])
def test_get_post_status_codes(post_id, expected_status):
    response = requests.get(
        f"{BASE_URL}/posts/{post_id}",
        timeout=10
    )

    assert response.status_code == expected_status
