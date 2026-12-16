"""Konfiguracja wspólna: opcje wiersza poleceń i przeglądarka."""
import pytest
from selenium import webdriver

import konfiguracja


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true",
                     help="uruchom przeglądarkę bez okna")
    parser.addoption("--base-url", default=konfiguracja.SKLEPTO_URL,
                     help="adres aplikacji SklepTO")


@pytest.fixture(scope="session")
def base_url(request):
    """Adres SklepTO: opcja --base-url albo konfiguracja.py."""
    return request.config.getoption("--base-url").rstrip("/")


@pytest.fixture
def driver(request):
    """Nowa przeglądarka Chrome dla każdego testu."""
    opcje = webdriver.ChromeOptions()
    if request.config.getoption("--headless"):
        opcje.add_argument("--headless")
    drv = webdriver.Chrome(options=opcje)   # Selenium Manager
    drv.set_window_size(1280, 900)
    drv.implicitly_wait(0)                  # tylko jawne oczekiwania
    yield drv
    drv.quit()
