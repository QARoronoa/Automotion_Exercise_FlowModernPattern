from playwright.sync_api import APIRequestContext
import logging

logger = logging.getLogger(__name__)

class BrandClient:
    def __init__ (self, api:APIRequestContext):
        self.api = api


    def get_all_brand_list(self):
        logger.info("GET /api/brandsList")
        response = self.api.get("/api/brandsList")
        logger.info(f"CODE HTTP{response.status}")

        if response.status >= 500:
            logger.error(f"CODE HTTP{response.status}")
            
        return response

    def put_brand_list(self):
        return self.api.put("api/brandsList")
