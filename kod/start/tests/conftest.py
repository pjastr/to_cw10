"""Fixture testów SklepTO: obiekty stron gotowe do użycia w teście."""
import urllib.request

import pytest

from dane.konta import JAN
from model_konta import ModelKonta
from pages import KalkulatorPage, LogowaniePage, ZamowieniaPage


@pytest.fixture
def kalkulator(driver, base_url):
    """Otwarta strona kalkulatora."""
    return KalkulatorPage(driver, base_url).otworz()


@pytest.fixture
def reset_bazy(base_url):
    """Dane początkowe SklepTO (bez przeglądarki)."""
    with urllib.request.urlopen(f"{base_url}/install.php?reset=1") as o:
        assert 'id="install-status">OK' in o.read().decode("utf-8")


# TODO (krok C5): logowanie – świeża baza i otwarta strona logowania
# TODO (krok C5): model – świeża baza i ModelKonta(driver, base_url)
# TODO (krok C7): zamowienia_jana – świeża baza, zalogowany jan,
#                 otwarta strona zamówień
