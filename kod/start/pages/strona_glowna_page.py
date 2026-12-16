"""Strona główna index.php."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class StronaGlownaPage(BasePage):
    SCIEZKA = "index.php"
    ZNACZNIK = (By.ID, "opis")

    def wyloguj_przez_adres(self):
        """Zdarzenie W wprost adresem – działa też bez zalogowania."""
        self.driver.get(f"{self.base_url}/wyloguj.php")
        return self.czekaj_na_strone()   # wyloguj.php -> index.php
