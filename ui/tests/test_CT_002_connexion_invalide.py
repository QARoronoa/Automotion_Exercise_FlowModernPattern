import allure
import pytest
from components.header_components import HeaderComponent
from flows.loginFlow import LoginFlow
from pages.LoginPage import LoginPage



@pytest.mark.parametrize("user_type", [
    "invalid_password",
    "invalid_email",
    "invalid_credentials"
])

def test_connexion_invalide(setup, fill_credential, user_type):
    login_flow = LoginFlow(setup)
    login_page = LoginPage(setup)

    with allure.step("se connecter"):
        login_flow.se_connecter(email=fill_credential[user_type]["email"],
                                 password=fill_credential[user_type]["password"])

    with allure.step("message d erreur sont visibles"):
        login_page.verifier_presence_message_erreur()