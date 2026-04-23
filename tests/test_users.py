import pytest
from utils.api_client import get_all_users, get_single_user


def test_get_all_users_status_code():
    response = get_all_users()
    assert response.status_code == 200


def test_get_all_users_data_type():
    response = get_all_users()
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_single_user_valid():
    response = get_single_user(1)
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data, dict)
    assert data["id"] == 1
    assert "name" in data
    assert "email" in data


def test_get_single_user_invalid():
    response = get_single_user(9999)
    assert response.status_code == 404


def test_headers():
    response = get_all_users()
    assert "application/json" in response.headers["Content-Type"]


def test_response_time():
    import time

    start = time.time()
    response = get_all_users()
    end = time.time()

    assert response.status_code == 200
    assert (end - start) < 2


@pytest.mark.parametrize("user_id", [1, 2, 3])
def test_multiple_users(user_id):
    response = get_single_user(user_id)
    assert response.status_code == 200