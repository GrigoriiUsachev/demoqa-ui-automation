import requests


def test_get_user():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users/1",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()
    assert data["id"] == 1
    assert "email" in data