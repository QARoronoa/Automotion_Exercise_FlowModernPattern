from playwright.sync_api import Page, expect


class HeaderComponent:
    def __init__(self, page: Page):
        self.page = page

    #locators

    #methodes
    def cliquer_sur_un_menu(self, menu:str):
        self.page.get_by_role("link", name = menu).click()