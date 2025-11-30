# tests/test_delete_user.py
import requests

def test_delete_user(base_url, headers):
    url = f"{base_url}/api/users/2"

    response = requests.delete(url, headers=headers)

    print(response.status_code)
    print(response.text)

    assert response.status_code == 204
