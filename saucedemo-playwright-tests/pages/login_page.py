import pytest
from playwright.sync_api import Page

URL_SITE = "https://www.saucedemo.com/"

class LoginPage: # on définit l'emplacement des éléments qui nous intéressent
    def __init__(self, page:Page) -> None:
        self.page = page
        self.champ_identifiant = page.locator('[data-test="username"]')
        self.champ_mot_de_passe = page.locator('[data-test="password"]')
        self.bouton_connexion = page.locator('[data-test="login-button"]')
        self.message_erreur = page.locator('[data-test="error"]')

    
    def ouvrir(self)-> None:
        self.page.goto(URL_SITE)

    def connexion(self, identifiant: str = "standard_user", mot_de_passe: str= "secret_sauce") -> None:
        self.champ_identifiant.fill(identifiant)
        self.champ_mot_de_passe.fill(mot_de_passe)
        self.bouton_connexion.click()



class BasketPage:
    def __init__(self, page: Page):
        self.page = page
        self.bouton_ajouter_article = page.locator("[data-test=\"add-to-cart-sauce-labs-backpack\"]")
        self.enlever_article = page.locator("[data-test=\"remove-sauce-labs-backpack\"]")
        self.cliquer_panier = page.locator("[data-test=\"shopping-cart-link\"]")

    def ajout_panier(self):
        self.bouton_ajouter_article.click()

    def ajout_regarder_panier(self):
        self.bouton_ajouter_article.click()
        self.cliquer_panier.click()
    
    def enlever_remettre(self):
        self.bouton_ajouter_article.click()
        self.enlever_article.click()

    def enlever_remettre_regarder_panier(self):
        self.bouton_ajouter_article.click()
        self.enlever_article.click()
        self.cliquer_panier.click() 

class PaymentPage:
    def __init__(self, page: Page):
        self.page = page
        self.champ_prenom = page.locator('[data-test="firstName"]')
        self.champ_nomDeFamille = page.locator('[data-test="lastName"]')
        self.champ_codePostale = page.locator('[data-test="postalCode"]')
        self.bouton_continuer = page.locator('[data-test="continue"]')
        self.bouton_finir = page.locator('[data-test="finish"]')

    def paiement(self, prenom: str = "Jeanne", nomDeFamille = "Martin", codePostale = "35000"):
        self.champ_prenom.fill(prenom)
        self.champ_nomDeFamille.fill(nomDeFamille)
        self.champ_codePostale.fill(codePostale)
        self.bouton_continuer.click()
