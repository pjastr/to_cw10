"""Strona zamowienia.php (wymaga zalogowania) i akcja.php."""
import re

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ZamowieniaPage(BasePage):
    SCIEZKA = "zamowienia.php"
    ZNACZNIK = (By.ID, "zamowienia")
    KWOTA = (By.ID, "kwota")
    NOWE = (By.ID, "nowe-zamowienie")

    def _wiersz(self, nr):
        return self.znajdz((By.ID, f"zam-{nr}"))

    def status(self, nr):
        """Kod stanu: NEW, PAID, SHIPPED, DELIVERED, CANCELLED."""
        return self._wiersz(nr).get_attribute("data-status")

    # TODO (krok B7): przyciski(nr) – zbiór akcji z widocznymi przyciskami
    # TODO (krok B7): wykonaj(nr, akcja) – klik przycisku, zwraca self
    # TODO (krok B7): wykonaj_przez_adres(nr, akcja) – akcja.php, self
    # TODO (krok B7): nowe_zamowienie(kwota) – zwraca numer zamówienia
