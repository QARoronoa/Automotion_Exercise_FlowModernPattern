from playwright.sync_api import APIRequestContext
from clients.ProductClient import ProductClient
from rich import print_json

def test_post_search_product(api:APIRequestContext):
    product_client = ProductClient(api)

    produit = "Blue Top"

    response = product_client.post_product_search(produit)
    responseBody = response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 200
