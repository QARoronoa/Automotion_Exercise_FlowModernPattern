from playwright.sync_api import Page
from components.header_components import HeaderComponent
from components.CartModalComponent import CartModalComponent
from pages.ProductPage import ProductPage
from pages.CartPage import CartPage
from pages.ProductDetailPage import ProductDetailPage
import logging
import allure

logger = logging.getLogger(__name__)

class CartFlow:
    def __init__(self, page: Page):
        self.header_component = HeaderComponent(page)
        self.cart_modal_component = CartModalComponent(page)
        self.product_page = ProductPage(page)
        self.cart_page = CartPage(page)
        self.product_detail_page = ProductDetailPage(page)


    def ajouter_produit_au_panier(self, article):
        with allure.step(f"Ajout l'{article} au panier"):
            self.header_component.cliquer_sur_un_menu(" Products")
            self.product_page.cliquer_sur_add_to_cart(article)
            self.cart_modal_component.cliquer_sur_boutton_view_cart()
            logger.info(f"Ajout au panier : {article}")
            

    def ajouter_produit_avec_quantite(self, article, quantite):
        self.header_component.cliquer_sur_un_menu(" Products")
        self.product_page.cliquer_sur_view_product(article)
        self.product_detail_page.saisir_une_quantite(quantite)
        self.product_detail_page.cliquer_sur_add_to_cart()
        self.cart_modal_component.cliquer_sur_boutton_view_cart()
