import allure
from playwright.sync_api import expect

from components.header_components import HeaderComponent


def test_navigation_login(setup):
    header_component = HeaderComponent(setup)

    with allure.step("clique sur login"):
        header_component.cliquer_sur_un_menu(" Signup / Login")
        expect(setup).to_have_title("Automation Exercise - Signup / Login")