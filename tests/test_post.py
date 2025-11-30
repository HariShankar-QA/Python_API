# tests/test_post_user.py
import requests

def test_post_create_user(base_url, headers):
    url = f"{base_url}/api/users"
    payload = {"name": "Arun", "job": "QA"}

    response = requests.post(url, json=payload, headers=headers)

    print(response.status_code)
    print(response.text)

    assert response.status_code == 201
