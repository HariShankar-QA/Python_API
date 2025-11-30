import pytest


@pytest.fixture(scope="session")
def base_url():
    return "https://reqres.in"


@pytest.fixture(scope="session")
def headers():
    return {
        "Content-Type": "application/json",
        "x-api-key": "reqres-free-v1"
    }
