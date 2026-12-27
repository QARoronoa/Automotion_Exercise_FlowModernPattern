from playwright.sync_api import APIRequestContext
from clients.ProductClient import ProductClient
from rich import print_json


def test_post_all_product_list(api:APIRequestContext):
    product_client = ProductClient(api)
    response = product_client.post_all_product_list()
    responseBody = response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 405
    assert responseBody["message"] == "This request method is not supported."