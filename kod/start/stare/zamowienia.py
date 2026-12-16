"""Funkcje pomocnicze: strona zamowienia.php i akcja.php."""
import re

from selenium.webdriver.common.by import By

from konfiguracja import SKLEPTO_URL
from pomocnicze import flash, kliknij_i_czekaj

# zamówienia jana po resecie bazy: stan -> numer zamówienia
ID_W_STANIE = {"NEW": 1, "PAID": 2, "SHIPPED": 3, "DELIVERED": 4,
               "CANCELLED": 5}
NAZWY = {"NEW": "Nowe", "PAID": "Opłacone", "SHIPPED": "Wysłane",
         "DELIVERED": "Dostarczone", "CANCELLED": "Anulowane"}


def wiersz(driver, id_zam):
    driver.get(f"{SKLEPTO_URL}/zamowienia.php")
    return driver.find_element(By.ID, f"zam-{id_zam}")


def status(driver, id_zam):
    return wiersz(driver, id_zam).get_attribute("data-status")


def przyciski(driver, id_zam):
    """Zbiór akcji, których przyciski są widoczne w wierszu."""
    elementy = wiersz(driver, id_zam).find_elements(
        By.CSS_SELECTOR, "td.akcje button")
    return {e.get_attribute("value") for e in elementy}


def kliknij_akcje(driver, id_zam, akcja):
    przycisk = wiersz(driver, id_zam).find_element(
        By.CSS_SELECTOR, f"button.akcja-{akcja}")
    kliknij_i_czekaj(driver, przycisk)
    return flash(driver)


def akcja_get(driver, id_zam, akcja):
    """Zdarzenie wywołane wprost adresem – z pominięciem UI."""
    driver.get(f"{SKLEPTO_URL}/akcja.php?id={id_zam}&akcja={akcja}")
    return flash(driver)


def nowe_zamowienie(driver, kwota):
    driver.get(f"{SKLEPTO_URL}/zamowienia.php")
    pole = driver.find_element(By.ID, "kwota")
    pole.clear()
    pole.send_keys(kwota)
    przycisk = driver.find_element(By.ID, "nowe-zamowienie")
    kliknij_i_czekaj(driver, przycisk)
    # komunikat: "Utworzono zamówienie #7."
    return int(re.search(r"#(\d+)", flash(driver)).group(1))
