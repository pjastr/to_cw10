"""Klasa pomocnicza do obsługi strony kalkulator.php (SklepTO)."""
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from konfiguracja import SKLEPTO_URL


class Kalkulator:
    def __init__(self, driver):
        self.driver = driver
        # w trakcie przeładowania strony Chrome potrafi zgłosić
        # ogólny WebDriverException zamiast "stale element"
        self.wait = WebDriverWait(
            driver, 5, ignored_exceptions=[WebDriverException])

    def otworz(self):
        self.driver.get(f"{SKLEPTO_URL}/kalkulator.php")
        return self

    def wypelnij(self, wartosc, karta=False, kod="",
                 dostawa="kurier"):
        pole = self.driver.find_element(By.ID, "wartosc")
        pole.clear()
        pole.send_keys(wartosc)
        checkbox = self.driver.find_element(By.ID, "karta")
        if checkbox.is_selected() != karta:
            checkbox.click()          # klikamy tylko, gdy trzeba
        pole_kodu = self.driver.find_element(By.ID, "kod")
        pole_kodu.clear()
        pole_kodu.send_keys(kod)
        radio = f"dostawa-{dostawa}"      # np. dostawa-paczkomat
        self.driver.find_element(By.ID, radio).click()
        return self

    def oblicz(self):
        przycisk = self.driver.find_element(By.ID, "oblicz")
        przycisk.click()
        # formularz GET przeładowuje stronę – czekamy na nową
        self.wait.until(EC.staleness_of(przycisk))
        return self

    def tekst(self, id_elementu):
        return self.driver.find_element(By.ID, id_elementu).text

    def wynik(self):
        """(rabat, koszt dostawy, do zapłaty) – teksty ze strony."""
        return (self.tekst("rabat"), self.tekst("koszt-dostawy"),
                self.tekst("do-zaplaty"))

    def bledy(self):
        elementy = self.driver.find_elements(By.CSS_SELECTOR,
                                             "#bledy li.blad")
        return [e.text for e in elementy]

    def jest_wynik(self):
        return len(self.driver.find_elements(By.ID, "wynik")) > 0

    def jest_info_o_kodzie(self):
        return len(self.driver.find_elements(By.ID, "kod-info")) > 0
