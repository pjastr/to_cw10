"""Wspólne funkcje pomocnicze dla stron SklepTO."""
from selenium.common.exceptions import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


def kliknij_i_czekaj(driver, element):
    """Kliknięcie, po którym przeglądarka ładuje nową stronę."""
    element.click()
    # w trakcie przeładowania Chrome potrafi zgłosić ogólny
    # WebDriverException zamiast "stale element" – ignorujemy go
    czekaj = WebDriverWait(driver, 5,
                           ignored_exceptions=[WebDriverException])
    czekaj.until(EC.staleness_of(element))


def flash(driver):
    """Tekst komunikatu #flash albo "" gdy go nie ma."""
    elementy = driver.find_elements(By.ID, "flash")
    return elementy[0].text if elementy else ""
