from playwright.sync_api import Page, expect


class HeaderComponent:
    def __init__(self, page: Page):
        self.page = page

    #locators
        self.bouton_logout = page.get_by_role("link", name="Logout")

    #methodes
    def cliquer_sur_un_menu(self, menu:str):
        self.page.get_by_role("link", name = menu).click()

    def vérifier_user_connecte(self):
        expect(self.page.locator("i[class='fa fa-user']")).to_be_visible()