"""Testy z pełnej tablicy decyzyjnej: jedna reguła = jeden test."""
import pytest

from tablica import IDS, NAZWY, TABLICA


@pytest.mark.parametrize(NAZWY, TABLICA, ids=IDS)
def test_regula(kalkulator, wartosc, karta, kod, rabat, dostawa,
                zaplata):
    kalkulator.wypelnij(wartosc, karta, kod).oblicz()
    # wszystkie akcje reguły sprawdzamy jedną asercją na krotce
    oczekiwany = (rabat, f"{dostawa} zł", f"{zaplata} zł")
    assert kalkulator.wynik() == oczekiwany
