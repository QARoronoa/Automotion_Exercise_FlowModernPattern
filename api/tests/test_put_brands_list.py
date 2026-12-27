from playwright.sync_api import APIRequestContext
from rich import print_json
from clients.BrandClient import BrandClient

def test_put_brands_list(api:APIRequestContext):
    brand_client = BrandClient(api)

    response = brand_client.put_brand_list()
    responseBody = response.json()
    print_json(data= responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 405
