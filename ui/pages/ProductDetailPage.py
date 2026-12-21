from playwright.sync_api import Page


class ProductDetailPage:
    def __init__(self, page: Page):
        self.page= page


    #locators
        self.champ_quantity = page.locator("#quantity")
        self.bouton_add_to_cart = page.get_by_role("button", name="Add to cart")

    #methodes

    def saisir_une_quantite(self, quantity):
        self.champ_quantity.fill(str(quantity))

    def cliquer_sur_add_to_cart(self):
        self.bouton_add_to_cart.click()