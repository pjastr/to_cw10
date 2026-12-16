"""Fixture „starego” kodu z ćw. 8a i 9a.

Przeglądarka (fixture driver) pochodzi z głównego conftest.py.
"""
import pytest
from selenium.webdriver.common.by import By

from kalkulator import Kalkulator
from konfiguracja import SKLEPTO_URL
from konto import HASLO, zaloguj


@pytest.fixture
def kalkulator(driver):
    """Otwarta strona kalkulatora opakowana w klasę pomocniczą."""
    return Kalkulator(driver).otworz()


@pytest.fixture
def sklep(driver):
    """Przeglądarka + baza SklepTO w stanie początkowym."""
    driver.get(f"{SKLEPTO_URL}/install.php?reset=1")
    assert driver.find_element(By.ID, "install-status").text == "OK"
    return driver


@pytest.fixture
def jan(sklep):
    """Świeża baza i zalogowany użytkownik jan."""
    assert zaloguj(sklep, HASLO) == "Zalogowano jako jan."
    return sklep
