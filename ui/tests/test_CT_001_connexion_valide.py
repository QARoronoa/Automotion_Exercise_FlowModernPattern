import allure
from playwright.sync_api import Page, expect
from components.header_components import HeaderComponent
from flows.loginFlow import LoginFlow
from pages.LoginPage import LoginPage

def test_connexion_valide(setup):
    header_components = HeaderComponent(setup)
    login_flow = LoginFlow(setup)

    with allure.step("se connecter"):
        login_flow.se_connecter(email="thierry52@example.net", password="test")

    with allure.step("le bouton logout est visible"):
        header_components.vérifier_user_connecte()