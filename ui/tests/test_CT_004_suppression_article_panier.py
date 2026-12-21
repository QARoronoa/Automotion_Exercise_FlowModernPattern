from pages.CartPage import CartPage
from flows.CartFlow import CartFlow
import allure



def test_suppression_produit_panier(setup):
    cart_flow = CartFlow(setup)
    cart_page = CartPage(setup)

    article = "Blue Top"

    with allure.step(f"Ajouter {article} panier"):
        cart_flow.ajouter_produit_au_panier(article)

    with allure.step("supprimer article panier"):
        cart_page.cliquer_sur_bouton_suppression(article)

    with allure.step("L'{article} n est plus visible"):
        cart_page.verifier_panier_vide()