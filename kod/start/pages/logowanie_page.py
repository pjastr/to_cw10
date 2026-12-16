"""Strona logowanie.php."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.strona_glowna_page import StronaGlownaPage


class LogowaniePage(BasePage):
    SCIEZKA = "logowanie.php"
    ZNACZNIK = (By.ID, "form-logowanie")
    LOGIN = (By.ID, "login")
    HASLO = (By.ID, "haslo")
    ZALOGUJ = (By.ID, "zaloguj")

    def wyslij(self, login, haslo):
        """Wysyła formularz bez założeń o wyniku (zdarzenie modelu)."""
        # TODO (krok B5)
        raise NotImplementedError("krok B5")

    def zaloguj(self, login, haslo):
        """Udane logowanie – przejście na stronę główną."""
        # TODO (krok B5): zwróć obiekt StronaGlownaPage
        raise NotImplementedError("krok B5")

    def zaloguj_niepoprawnie(self, login, haslo):
        """Nieudane logowanie – zostajemy na stronie logowania."""
        # TODO (krok B5): zwróć self
        raise NotImplementedError("krok B5")
