"""Komponenty wspólne dla wielu stron: menu i komunikat flash."""
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def kliknij_i_czekaj_na_nowa_strone(driver, lokalizator, timeout=5):
    """Klika element i czeka, aż przeglądarka załaduje nową stronę."""
    stary = driver.find_element(By.TAG_NAME, "html")
    WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable(lokalizator)).click()
    # w trakcie przeładowania Chrome potrafi zgłosić ogólny
    # WebDriverException zamiast "stale element" – ignorujemy go
    WebDriverWait(driver, timeout,
                  ignored_exceptions=[WebDriverException]
                  ).until(EC.staleness_of(stary))


class Menu:
    """Pasek menu (nagłówek każdej strony)."""
    ZALOGOWANY = (By.ID, "zalogowany")
    WYLOGUJ = (By.ID, "nav-wyloguj")

    def __init__(self, driver):
        self.driver = driver

    def zalogowany_jako(self):
        """Login zalogowanego użytkownika albo None."""
        elementy = self.driver.find_elements(*self.ZALOGOWANY)
        if not elementy:
            return None
        return elementy[0].text.removeprefix("Zalogowano: ")

    def wyloguj(self):
        kliknij_i_czekaj_na_nowa_strone(self.driver, self.WYLOGUJ)


class Flash:
    """Komunikat #flash wyświetlany po przekierowaniu."""
    LOKALIZATOR = (By.ID, "flash")

    def __init__(self, driver, wait):
        self.driver = driver
        self.wait = wait

    def tekst(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.LOKALIZATOR)).text
