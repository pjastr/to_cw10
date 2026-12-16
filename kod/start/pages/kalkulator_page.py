"""Strona kalkulator.php – kalkulator zamówienia (ćw. 8a)."""
from urllib.parse import urlencode

from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class KalkulatorPage(BasePage):
    SCIEZKA = "kalkulator.php"
    ZNACZNIK = (By.ID, "form-kalkulator")
    # formularz
    WARTOSC = (By.ID, "wartosc")
    KARTA = (By.ID, "karta")
    # TODO (krok B3): KOD, OBLICZ
    # TODO (krok B3): wynik i błędy – WYNIK, RABAT, KOSZT_DOSTAWY,
    #                 DO_ZAPLATY, KOD_INFO, BLEDY (#bledy li.blad)

    def oblicz(self, wartosc, karta=False, kod="", dostawa="kurier"):
        """Wypełnia formularz i klika „Oblicz”."""
        # TODO (krok B3): na wzór Kalkulator.wypelnij + oblicz
        raise NotImplementedError("krok B3")

    def oblicz_przez_adres(self, wartosc, karta=False, kod="",
                           dostawa="kurier"):
        """To samo bez formularza: parametry GET w adresie."""
        # TODO (krok B4): na wzór funkcji adres() ze stare/test_get.py
        raise NotImplementedError("krok B4")

    def wynik(self):
        """(rabat, koszt dostawy, do zapłaty) – teksty ze strony."""
        return self.rabat(), self.koszt_dostawy(), self.do_zaplaty()

    # TODO (krok B4): rabat(), koszt_dostawy(), do_zaplaty(), bledy(),
    #                 jest_wynik(), jest_info_o_kodzie()
