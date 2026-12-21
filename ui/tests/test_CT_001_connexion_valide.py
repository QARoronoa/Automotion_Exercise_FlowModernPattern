import allure
from components.header_components import HeaderComponent
from flows.loginFlow import LoginFlow



def test_connexion_valide(setup, fill_credential):
    header_components = HeaderComponent(setup)
    login_flow = LoginFlow(setup)

    with allure.step("se connecter"):
        login_flow.se_connecter(email=fill_credential["valid_user"]["email"],
                                 password=fill_credential["valid_user"]["password"])

    with allure.step("le bouton logout est visible"):
        header_components.vérifier_user_connecte()