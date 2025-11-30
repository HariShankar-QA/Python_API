# tests/test_get_user.py
import requests

def test_get_user_not_found(base_url, headers):
    url = f"{base_url}/api/users/23"

    response = requests.get(url, headers=headers)

    print(response.status_code)
    print(response.text)

    assert response.status_code == 404
