from pages.CartPage import CartPage
from flows.CartFlow import CartFlow
import allure



def test_verifier_calcul_prix_total_panier(setup):
    cart_flow = CartFlow(setup)
    cart_page = CartPage(setup)

    article = "Blue Top"
    quantite = 3
    prix_total = 1500
    prix_unitaire = 500

    with allure.step("Ajouter produits aux paniers et modifier quantite"):
        cart_flow.ajouter_produit_avec_quantite(article, quantite)


    with allure.step("verifier la quantite article et le prix total"):
        cart_page.verifier_quantite_article(article, quantite)
        cart_page.verifier_prix_total_article(article, prix_total)
        assert prix_total == prix_unitaire * quantite