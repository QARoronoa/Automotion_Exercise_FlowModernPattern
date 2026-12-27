from playwright.sync_api import APIRequestContext
from clients.ProductClient import ProductClient
from rich import print_json

def test_post_search_product_without_product(api:APIRequestContext):
    product_client = ProductClient(api)

    response = product_client.post_product_search_without_product()
    responseBody = response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 400
    assert responseBody["message"] == "Bad request, search_product parameter is missing in POST request."
