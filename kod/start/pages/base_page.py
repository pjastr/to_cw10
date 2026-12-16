"""Klasa bazowa wszystkich obiektów stron (Page Object Model)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.komponenty import Flash, Menu, kliknij_i_czekaj_na_nowa_strone


class BasePage:
    SCIEZKA = ""                      # np. "logowanie.php"
    ZNACZNIK = (By.TAG_NAME, "main")  # element obecny tylko na tej stronie
    TIMEOUT = 5

    def __init__(self, driver, base_url):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, self.TIMEOUT)
        self.menu = Menu(driver)
        self.flash = Flash(driver, self.wait)

    def otworz(self, parametry=""):
        """Otwiera stronę; parametry: np. "?id=1" albo ""."""
        self.driver.get(f"{self.base_url}/{self.SCIEZKA}{parametry}")
        return self.czekaj_na_strone()

    def czekaj_na_strone(self):
        self.znajdz(self.ZNACZNIK)
        return self

    def znajdz(self, lokalizator):
        return self.wait.until(
            EC.visibility_of_element_located(lokalizator))

    def znajdz_wszystkie(self, lokalizator):
        return self.driver.find_elements(*lokalizator)

    def jest(self, lokalizator):
        """Czy element jest na stronie (bez czekania)."""
        return len(self.znajdz_wszystkie(lokalizator)) > 0

    # TODO (krok B2): kliknij(lokalizator) – czeka, aż element będzie
    #                 klikalny (EC.element_to_be_clickable), i klika
    # TODO (krok B2): wpisz(lokalizator, tekst) – znajdz, clear, send_keys
    # TODO (krok B2): tekst(lokalizator) – tekst widocznego elementu

    def wyslij_formularz(self, przycisk):
        """Klika przycisk i czeka na przeładowanie strony."""
        kliknij_i_czekaj_na_nowa_strone(self.driver, przycisk,
                                        self.TIMEOUT)
