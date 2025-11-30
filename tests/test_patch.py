# tests/test_patch_user.py
import requests

def test_patch_update_user(base_url, headers):
    url = f"{base_url}/api/users/2"
    payload = {"job": "Senior Tester"}

    response = requests.patch(url, headers=headers, json=payload)

    print(response.status_code)
    print(response.text)

    assert response.status_code == 200
