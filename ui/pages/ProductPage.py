from playwright.sync_api import Page

class ProductPage:
    def __init__(self, page: Page):
        self.page = page


#locators
        self.bouton_add_to_cart = page.get_by_text("Add to cart")

#methodes
    def cliquer_sur_add_to_cart(self, article):
        self.page.locator(".product-image-wrapper", has_text=article).get_by_text("Add to cart").click()

    def cliquer_sur_view_product(self,article):
        self.page.locator(".product-image-wrapper", has_text=article).get_by_role("link", name="View Product").click()