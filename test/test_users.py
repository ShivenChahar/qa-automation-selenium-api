import json
from utils.api_client import APIClient

client = APIClient()

def test_get_users(api_client):
    response = client.get("/users")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_user(api_client):
    with open("data/test_data.json") as f:
        data = json.load(f)

    payload = data["create_user"]
    response = client.post("/users", payload)

    assert response.status_code == 201
    assert response.json()["name"] == "test"


def test_delete_user(api_client):
    response = client.delete("/users/1")

    assert response.status_code == 200