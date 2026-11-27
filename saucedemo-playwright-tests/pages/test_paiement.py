from pages.login_page import BasketPage, LoginPage

from pages.login_page import PaymentPage

from playwright.sync_api import Page, expect

def connexion_normale(page: Page):
    login = LoginPage(page) # créer un objet LoginPage en lui donnant l'onglet du navig
    login.connexion() # appeller la méthode connexion dans classes.py

def panier_normale(page: Page):
    panier = BasketPage(page)
    panier.ajout_regarder_panier()

def test_paiement_normale(page: Page):
    connexion_normale(page)
    panier_normale(page)

    page.locator('[data-test="checkout"]').click()

    paiement = PaymentPage(page)
    paiement.paiement()

    page.locator('[data-test="finish"]').click()
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")

