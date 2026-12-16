"""Przejścia między stanami konta: A0, A1, A2, Z, L."""
import pytest

from konto import (HASLO, ZDARZENIA, przejdz_sciezke, stan_konta,
                   wiersz_konta, wyloguj, zaloguj, odblokuj)


def test_wszystkie_stany(sklep):
    przejdz_sciezke(sklep, "A0 P L W A0 B A1 B A2 B Z")


@pytest.mark.parametrize("sciezka", [   # 0-switch: 8 przejść
    pytest.param("A0 P L", id="A0-P-L"),
    pytest.param("A0 B A1", id="A0-B-A1"),
    pytest.param("A0 B A1 P L", id="A1-P-L"),
    pytest.param("A0 B A1 B A2", id="A1-B-A2"),
    pytest.param("A0 B A1 B A2 P L", id="A2-P-L"),
    pytest.param("A0 B A1 B A2 B Z", id="A2-B-Z"),
    pytest.param("A0 P L W A0", id="L-W-A0"),
    pytest.param("A0 B A1 B A2 B Z O A0", id="Z-O-A0"),
])
def test_przejscie_poprawne(sklep, sciezka):
    przejdz_sciezke(sklep, sciezka)


@pytest.mark.parametrize("sciezka, zdarzenie", [
    pytest.param("A0 B A1 B A2 B Z", "P", id="Z-P"),
    pytest.param("A0 B A1 B A2 B Z", "B", id="Z-B"),
    pytest.param("A0", "W", id="A0-W"),
    pytest.param("A0 B A1", "W", id="A1-W"),
    pytest.param("A0 B A1 B A2", "W", id="A2-W"),
    pytest.param("A0 B A1 B A2 B Z", "W", id="Z-W"),
])
def test_przejscie_niepoprawne(sklep, sciezka, zdarzenie):
    przejdz_sciezke(sklep, sciezka)
    stan_przed = sciezka.split()[-1]
    ZDARZENIA[zdarzenie](sklep)
    assert stan_konta(sklep) == stan_przed   # stan bez zmian


@pytest.mark.parametrize("sciezka", ["A0", "A0 B A1",
                                     "A0 B A1 B A2", "A0 P L"])
def test_brak_odblokowania_dla_aktywnego(sklep, sciezka):
    przejdz_sciezke(sklep, sciezka)
    _, status, jest_przycisk = wiersz_konta(sklep)
    assert status == "ACTIVE"
    assert not jest_przycisk      # zdarzenie O niedostępne w UI


def test_zablokowane_konto_poprawne_haslo(sklep):
    komunikat = zaloguj(sklep, "Haslo123", login="zablokowany")
    assert komunikat == ("Konto jest zablokowane. "
                         "Skontaktuj się z administratorem.")
    assert stan_konta(sklep, "zablokowany") == "Z"


@pytest.mark.parametrize("sciezka", [   # 1-switch: 12 par przejść
    pytest.param("A0 B A1 B A2 P L W A0 B A1", id="S1"),
    pytest.param("A0 B A1 P L W A0 P L", id="S2"),
    pytest.param("A0 P L W A0 B A1 B A2 B Z O A0 B A1", id="S3"),
    pytest.param("A0 B A1 B A2 B Z O A0 P L", id="S4"),
])
def test_pary_przejsc(sklep, sciezka):
    przejdz_sciezke(sklep, sciezka)


def test_licznik_zerowany_po_zalogowaniu(sklep):
    # czarna skrzynka: tylko komunikaty (B, B, P, W, B)
    zaloguj(sklep, "zle-haslo")
    zaloguj(sklep, "zle-haslo")
    assert zaloguj(sklep, HASLO) == "Zalogowano jako jan."
    assert wyloguj(sklep) == "Wylogowano."
    assert zaloguj(sklep, "zle-haslo") == (
        "Błędny login lub hasło. Pozostało prób: 2.")


def test_odblokowanie_w_panelu(sklep):
    przejdz_sciezke(sklep, "A0 B A1 B A2 B Z")
    assert wiersz_konta(sklep) == (3, "LOCKED", True)
    assert odblokuj(sklep) == "Odblokowano konto jan."
    assert wiersz_konta(sklep) == (0, "ACTIVE", False)
    assert zaloguj(sklep, HASLO) == "Zalogowano jako jan."
