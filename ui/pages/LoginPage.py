from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page:Page):
        self.page = page


    #locators
        self.champ_login_email = page.locator('input[data-qa="login-email"]')
        self.champ_password = page.locator('input[data-qa="login-password"]')
        self.bouton_login = page.get_by_role("button", name="Login")

    #methodes

    def saisir_adresse_mail_login(self, email):
        self.champ_login_email.fill(email)

    def saisir_un_password(self, password):
        self.champ_password.fill(password)

    def cliquer_sur_login_bouton(self):
        self.bouton_login.click()