import requests
from utils.config import BASE_URL
from utils.logger import get_logger

logger = get_logger()

class APIClient:

    def get(self, endpoint):
        url = f"{BASE_URL}{endpoint}"
        logger.info(f"GET {url}")
        response = requests.get(url)
        logger.info(f"Response: {response.status_code}")
        return response

    def post(self, endpoint, data):
        url = f"{BASE_URL}{endpoint}"
        logger.info(f"POST {url} | Data: {data}")
        response = requests.post(url, json=data)
        logger.info(f"Response: {response.status_code}")
        return response

    def delete(self, endpoint):
        url = f"{BASE_URL}{endpoint}"
        logger.info(f"DELETE {url}")
        response = requests.delete(url)
        logger.info(f"Response: {response.status_code}")
        return response



# class ApiClient:
#
#     def get(self, endpoint):
#         return requests.get(f"{BASE_URL}{endpoint}")
#     def post(self, endpoint, data):
#         return requests.post(f"{BASE_URL}{endpoint}", json=data)
#     def put(self, endpoint, data):
#         return requests.put(f"{BASE_URL}{endpoint}", json=data)
#     def delete(self, endpoint):
#         return requests.delete(f"{BASE_URL}{endpoint}")