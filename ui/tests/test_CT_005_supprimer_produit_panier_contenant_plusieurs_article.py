from pages.CartPage import CartPage
from flows.CartFlow import CartFlow
import allure



def test_suppression_produit_panier(setup):
    cart_flow = CartFlow(setup)
    cart_page = CartPage(setup)

    articles = ["Blue Top", "Men Tshirt"]
    article_supprime = "Men Tshirt"
    article_présent = "Blue Top"

    with allure.step(f"Ajouter {articles} panier"):
        for e in articles:
            cart_flow.ajouter_produit_au_panier(e)
    
    with allure.step("supprimer article panier"):
        cart_page.cliquer_sur_bouton_suppression(article_supprime)

    with allure.step(f"L'{article_supprime} n est plus visible"):
        cart_page.verifier_abscence_article(article_supprime)

    with allure.step(f"l {article_présent} est visible dans le panier"):
        cart_page.verifier_presence_article(article_présent)

    

