from playwright.sync_api import APIRequestContext
from rich import print_json

def test_smoke_api(api:APIRequestContext):
    response = api.get("/api/productsList")
    responseBody =response.json()
    print_json(data=responseBody)

    assert response.status == 200
