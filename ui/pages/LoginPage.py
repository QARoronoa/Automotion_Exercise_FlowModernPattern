from playwright.sync_api import Page, expect


class LoginPage:
    def __init__(self, page:Page):
        self.page = page


    #locators
        self.champ_login_email = page.locator('input[data-qa="login-email"]')
        self.champ_password = page.locator('input[data-qa="login-password"]')
        self.bouton_login = page.get_by_role("button", name="Login")
        self.message_erreur_connexion = page.get_by_text("Your email or password is incorrect!", exact=True)

    #methodes

    def saisir_adresse_mail_login(self, email):
        self.champ_login_email.fill(email)

    def saisir_un_password(self, password):
        self.champ_password.fill(password)

    def cliquer_sur_login_bouton(self):
        self.bouton_login.click()

    def verifier_presence_message_erreur(self):
        expect(self.message_erreur_connexion).to_be_visible