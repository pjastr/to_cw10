"""Cykl życia zamówienia: 5 stanów x 4 zdarzenia (akcje)."""
import pytest

from zamowienia import (ID_W_STANIE, NAZWY, akcja_get,
                        kliknij_akcje, nowe_zamowienie,
                        przyciski, status)

STANY = ["NEW", "PAID", "SHIPPED", "DELIVERED", "CANCELLED"]
AKCJE = ["oplac", "wyslij", "dostarcz", "anuluj"]
# model (specyfikacja): (stan, akcja) -> stan docelowy
PRZEJSCIA = {
    ("NEW", "oplac"): "PAID",
    ("NEW", "anuluj"): "CANCELLED",
    ("PAID", "wyslij"): "SHIPPED",
    ("PAID", "anuluj"): "CANCELLED",
    ("SHIPPED", "dostarcz"): "DELIVERED",
}
NIEDOZWOLONE = [(s, a) for s in STANY for a in AKCJE
                if (s, a) not in PRZEJSCIA]          # 20 - 5 = 15


@pytest.mark.parametrize("stan, akcja", list(PRZEJSCIA))
def test_przejscie_poprawne_ui(jan, stan, akcja):
    id_zam, cel = ID_W_STANIE[stan], PRZEJSCIA[(stan, akcja)]
    komunikat = kliknij_akcje(jan, id_zam, akcja)
    assert komunikat == (f"Zamówienie #{id_zam}: "
                         f"{NAZWY[stan]} → {NAZWY[cel]}.")
    assert status(jan, id_zam) == cel


@pytest.mark.parametrize("stan, akcja", NIEDOZWOLONE)
def test_przejscie_niedozwolone_get(jan, stan, akcja):
    id_zam = ID_W_STANIE[stan]
    komunikat = akcja_get(jan, id_zam, akcja)
    assert komunikat == (f"Niedozwolone przejście: "
                         f"{NAZWY[stan]} → {akcja}.")
    assert status(jan, id_zam) == stan       # stan bez zmian


@pytest.mark.parametrize("stan", STANY)
def test_przyciski_tylko_dozwolonych_akcji(jan, stan):
    oczekiwane = {a for (s, a) in PRZEJSCIA if s == stan}
    assert przyciski(jan, ID_W_STANIE[stan]) == oczekiwane


@pytest.mark.parametrize("sciezka", [
    pytest.param("NEW oplac PAID wyslij SHIPPED dostarcz DELIVERED",
                 id="pelna"),
    pytest.param("NEW anuluj CANCELLED", id="anuluj-nowe"),
    pytest.param("NEW oplac PAID anuluj CANCELLED",
                 id="anuluj-oplacone"),
])
def test_sciezka_nowego_zamowienia(jan, sciezka):
    kroki = sciezka.split()
    id_zam = nowe_zamowienie(jan, "55.50")
    assert status(jan, id_zam) == kroki[0]
    for i in range(1, len(kroki), 2):
        kliknij_akcje(jan, id_zam, kroki[i])
        assert status(jan, id_zam) == kroki[i + 1], kroki[:i + 2]
    assert przyciski(jan, id_zam) == set()   # stan końcowy
