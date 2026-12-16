"""Strona admin.php – lista kont i odblokowanie."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class AdminPage(BasePage):
    SCIEZKA = "admin.php"
    ZNACZNIK = (By.ID, "uzytkownicy")

    def _wiersz(self, login):
        return self.znajdz((By.CSS_SELECTOR,
                            f"#uzytkownicy tr[data-login='{login}']"))

    def wiersz(self, login):
        """(nieudane próby, status, czy jest przycisk „Odblokuj”)."""
        # TODO (krok B6): na wzór funkcji wiersz_konta ze stare/konto.py
        raise NotImplementedError("krok B6")

    def odblokuj(self, login):
        # TODO (krok B6): kliknij przycisk w wierszu konta, zwróć self
        raise NotImplementedError("krok B6")
