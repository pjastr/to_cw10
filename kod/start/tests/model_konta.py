"""Model stanów konta (specyfikacja z ćw. 9a) – warstwa testów.

Stany: A0, A1, A2 (aktywne, 0–2 błędy), Z (zablokowane), L (zalogowany).
Zdarzenia: P (poprawne hasło), B (błędne hasło), W (wylogowanie),
O (odblokowanie przez administratora).
"""
from dane.konta import JAN, ZLE_HASLO
from pages import AdminPage, LogowaniePage, StronaGlownaPage


class ModelKonta:
    def __init__(self, driver, base_url, konto=JAN):
        self.driver = driver
        self.base_url = base_url
        self.login, self.haslo = konto
        self.zdarzenia = {"P": self.poprawne_haslo,
                          "B": self.bledne_haslo,
                          "W": self.wylogowanie,
                          "O": self.odblokowanie}

    # --- zdarzenia: wykonują akcję przez obiekty stron, zwracają flash
    def poprawne_haslo(self):
        return self._logowanie(self.haslo)

    def bledne_haslo(self):
        return self._logowanie(ZLE_HASLO)

    def _logowanie(self, haslo):
        # TODO (krok C5): LogowaniePage – otworz, wyslij, flash.tekst()
        raise NotImplementedError("krok C5")

    def wylogowanie(self):
        # TODO (krok C5): StronaGlownaPage.wyloguj_przez_adres()
        raise NotImplementedError("krok C5")

    def odblokowanie(self):
        # TODO (krok C5): AdminPage – otworz, odblokuj, flash.tekst()
        raise NotImplementedError("krok C5")

    # --- obserwacja stanu i ścieżki
    def stan(self):
        """Nazwa stanu z modelu na podstawie admin.php i menu."""
        # TODO (krok C5): na wzór funkcji stan_konta ze stare/konto.py
        raise NotImplementedError("krok C5")

    def przejdz(self, sciezka):
        """Ścieżka "A0 B A1 P L": stan, zdarzenie, stan, ..."""
        kroki = sciezka.split()
        stan = self.stan()
        assert stan == kroki[0], f"start: jest {stan}"
        for i in range(1, len(kroki), 2):
            self.zdarzenia[kroki[i]]()
            stan = self.stan()
            dotad = " ".join(kroki[:i + 2])   # pokaże, który krok padł
            assert stan == kroki[i + 1], f"{dotad}: jest {stan}"
