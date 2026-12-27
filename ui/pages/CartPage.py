from playwright.sync_api import Page, expect


class CartPage:
    def __init__(self,page: Page):
        self.page = page

    #locators 
        self.bouton_suppression_article = page.locator(".cart_quantity_delete")
        self.message_panier_vide = page.get_by_text("Cart is empty!")
                                            
    #methodes
    def verifier_presence_article(self, article):
        expect(self.page.get_by_text(article)).to_be_visible()

    def verifier_abscence_article(self, article):
        expect(self.page.locator("tr", has_text=article)).not_to_be_visible()

    def cliquer_sur_bouton_suppression(self, article):
        self.page.locator("tr", has_text=article).locator(".cart_quantity_delete").click()

    def verifier_panier_vide(self):
        expect(self.message_panier_vide).to_be_visible()

    def verifier_quantite_article(self, article, quantite):
        expect(self.page.locator("tr", has_text=article).locator(".disabled")).to_have_text(str(quantite))

    def verifier_prix_total_article(self, article, prix_total):
        expect(self.page.locator("tr", has_text=article).locator(".cart_total_price")).to_have_text((f"Rs. {prix_total}"))