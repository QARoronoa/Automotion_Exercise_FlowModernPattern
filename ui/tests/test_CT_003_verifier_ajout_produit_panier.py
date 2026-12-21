import pytest
from pages.CartPage import CartPage
from flows.CartFlow import CartFlow
import allure

@pytest.mark.parametrize("article",[
    "Blue Top",
    "Men Tshirt",
    "Summer White Top"
])


def test_verifier_article_panier(setup, article):
    cart_flow = CartFlow(setup)
    cart_page = CartPage(setup)

    


    with allure.step(f"Ajouter {article} panier"):
        cart_flow.ajouter_produit_au_panier(article)

    with allure.step("verifier {article} visible dans le panier"):
        cart_page.verifier_presence_article(article)