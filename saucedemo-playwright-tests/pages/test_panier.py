#test_panier
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage

from pages.login_page import PaymentPage

from pages.login_page import BasketPage

# use BasketPage

# fonction connexion
def connexion_normale(page: Page):
    login = LoginPage(page) # créer un objet LoginPage en lui donnant l'onglet du navig
    login.connexion() # appeller la méthode connexion dans classes.py

# P1 : panier normal : ajout (class), 
def test_ajout_panier (page: Page):
    connexion_normale(page)

    article = BasketPage(page)
    article.ajout_panier()

    expect(page.locator("[data-test=\"remove-sauce-labs-backpack\"]")).to_be_visible()
    expect(page.locator("[data-test=\"shopping-cart-badge\"]")).to_have_count(1)

#def test_ajout_regarder_panier(p):
  #  connexion_normale(page)

 #   article = BasketPage(page)
   # article.ajout_regarder_panier()

  #  expect
  
#def test_enlever_remettre (page: Page):
   #  connexion_normale()

 #    article = BasketPage(page)
 #    article.enlever_remettre_article()

 #   expect(page.get_by_text("Sauce Labs Backpackcarry.")).to_be_visible()
    


 # P3 : l'article est conservé dans le panier après déconnexion et reconnexion

 

    # P4 : il est impossible de commander avec un panier vide
