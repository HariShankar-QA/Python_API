import pytest
import requests

@pytest.mark.parametrize(
    "user_id, new_job",
    [
        (2, "Manager"),
        (3, "Director")
    ]
)
def test_update_user(base_url, headers, user_id, new_job):

    url = f"{base_url}/api/users/{user_id}"
    payload = {"job": new_job}

    response = requests.put(url, json=payload, headers=headers)

    assert response.status_code == 200
    assert response.json().get("job") == new_job