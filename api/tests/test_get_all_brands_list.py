from clients.BrandClient import BrandClient
from rich import print_json



def test_get_all_brands_list(api):
    brand_client = BrandClient(api)

    response= brand_client.get_all_brand_list()
    responseBody = response.json()
    print_json(data=responseBody)

    assert response.status == 200
    assert responseBody["responseCode"] == 200