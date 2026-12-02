import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def test_get_post_returns_200():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    assert response.status_code == 200


def test_get_post_has_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    body = response.json()

    assert body["id"] == 1
    assert "title" in body
    assert "body" in body
