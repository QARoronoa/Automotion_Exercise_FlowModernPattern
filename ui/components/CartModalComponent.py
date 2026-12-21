from playwright.sync_api import Page


class CartModalComponent:
    def __init__(self, page: Page):
        self.page = page


    #locators
        self.bouton_view_cart = page.get_by_role("link", name="View Cart", exact=True)
        self.bouton_continue_shopping = page.get_by_role("button", name="Continue Shopping")

    #methodes

    def cliquer_sur_boutton_view_cart(self):
        self.bouton_view_cart.click()

    def cliquer_sur_boutton_continue_shopping(self):
        self.bouton_continue_shopping.click()