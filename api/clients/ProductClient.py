from playwright.sync_api import APIRequestContext
import logging


logger = logging.getLogger(__name__)

class ProductClient:
    def __init__ (self, api: APIRequestContext):
        self.api = api


    def get_all_products_list(self):
        logger.info("GET /api/productsList")
        response = self.api.get("/api/productsList")
        logger.info(f"HTTP_Status : {response.status}")
        if response.status >= 500 :
             logger.error(f"HTTP_Status : {response.status}")
        logger.debug(f"responseBody{response.json()}")
        return response
        
        

    def post_all_product_list(self):
        logger.info("POST /api/productsList")
        response = self.api.post("/api/productsList")
        logger.info(f"HTTP_status : {response.status}")
        return response


    def post_product_search(self, product):
        data = {"search_product" : product}
        return self.api.post("/api/searchProduct", form=data)

    def post_product_search_without_product(self):
            return self.api.post("/api/searchProduct")
        