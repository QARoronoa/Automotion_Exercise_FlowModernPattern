from playwright.sync_api import APIRequestContext
from clients.ProductClient import ProductClient
from rich import print_json
import logging 

logger = logging.getLogger(__name__)

def test_get_list_product(api:APIRequestContext):
    
    product_client = ProductClient(api)


    response = product_client.get_all_products_list()
    responseBody =response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 200
    assert responseBody["products"] != []
    assert responseBody["products"][0]["name"] == "Blue Top"
    assert responseBody["products"][0]["price"] == "Rs. 500"

    for product in responseBody["products"]:
        assert product["name"] != ""


