import allure
import logging
from playwright.sync_api import Page
from pages.LoginPage import LoginPage
from components.header_components import HeaderComponent

logger = logging.getLogger(__name__)

class LoginFlow:
    def __init__(self, page: Page):
        self.login_page = LoginPage(page)
        self.header_component = HeaderComponent(page)

    def se_connecter(self, email, password):
        logger.info("Début du processus de connexion")
        with allure.step("se connecter"):
            self.header_component.cliquer_sur_un_menu("Signup / Login")
            self.login_page.saisir_adresse_mail_login(email)
            self.login_page.saisir_un_password(password)
            self.login_page.cliquer_sur_login_bouton()
            logger.info("Formulaire de connexion soumis")


