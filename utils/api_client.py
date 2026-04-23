import requests
from utils.logger import get_logger

logger = get_logger()

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_all_users():
    logger.info("Fetching all users")
    response = requests.get(f"{BASE_URL}/users")
    logger.info(f"Status Code: {response.status_code}")
    return response


def get_single_user(user_id: int):
    logger.info(f"Fetching user with ID: {user_id}")
    response = requests.get(f"{BASE_URL}/users/{user_id}")
    logger.info(f"Status Code: {response.status_code}")
    return response