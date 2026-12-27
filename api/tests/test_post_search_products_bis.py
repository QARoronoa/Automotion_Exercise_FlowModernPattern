from playwright.sync_api import APIRequestContext
import pytest
from clients.ProductClient import ProductClient
from rich import print_json



@pytest.mark.parametrize("product",[
       "Blue Top",
        "Men Tshirt",
        "Summer White Top"
    ])

def test_post_search_product(api:APIRequestContext, product):
    product_client = ProductClient(api)


    response = product_client.post_product_search(product)
    responseBody = response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 200
