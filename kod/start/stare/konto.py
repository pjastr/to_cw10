"""Model stanów konta i funkcje pomocnicze: logowanie, admin.php."""
from selenium.webdriver.common.by import By

from konfiguracja import SKLEPTO_URL
from pomocnicze import flash, kliknij_i_czekaj

LOGIN, HASLO = "jan", "Haslo123"


def zaloguj(driver, haslo, login=LOGIN):
    driver.get(f"{SKLEPTO_URL}/logowanie.php")
    driver.find_element(By.ID, "login").send_keys(login)
    driver.find_element(By.ID, "haslo").send_keys(haslo)
    kliknij_i_czekaj(driver, driver.find_element(By.ID, "zaloguj"))
    return flash(driver)


def wyloguj(driver):
    driver.get(f"{SKLEPTO_URL}/wyloguj.php")   # jak link "Wyloguj"
    return flash(driver)


def wiersz_konta(driver, login=LOGIN):
    """Wiersz w admin.php: (nieudane próby, status, przycisk?)."""
    driver.get(f"{SKLEPTO_URL}/admin.php")
    selektor = f"#uzytkownicy tr[data-login='{login}']"
    wiersz = driver.find_element(By.CSS_SELECTOR, selektor)
    proby = wiersz.find_element(By.CSS_SELECTOR, "td.proby").text
    status = wiersz.find_element(By.CSS_SELECTOR, "td.status").text
    przycisk = wiersz.find_elements(By.CSS_SELECTOR,
                                    "button.odblokuj")
    return int(proby), status, len(przycisk) == 1


def odblokuj(driver, login=LOGIN):
    driver.get(f"{SKLEPTO_URL}/admin.php")
    selektor = f"tr[data-login='{login}'] button.odblokuj"
    przycisk = driver.find_element(By.CSS_SELECTOR, selektor)
    kliknij_i_czekaj(driver, przycisk)
    return flash(driver)


def stan_konta(driver, login=LOGIN):
    """Nazwa stanu z modelu: A0, A1, A2, Z (zablokowane), L."""
    proby, status, _ = wiersz_konta(driver, login)
    naglowek = driver.find_elements(By.ID, "zalogowany")
    if naglowek and naglowek[0].text == f"Zalogowano: {login}":
        return "L"
    return "Z" if status == "LOCKED" else f"A{proby}"


# zdarzenia modelu: P – poprawne hasło, B – błędne hasło,
# W – wylogowanie, O – odblokowanie przez administratora
ZDARZENIA = {
    "P": lambda driver: zaloguj(driver, HASLO),
    "B": lambda driver: zaloguj(driver, "zle-haslo"),
    "W": wyloguj,
    "O": odblokuj,
}


def przejdz_sciezke(driver, sciezka):
    """Ścieżka "A0 B A1 P L": stan, zdarzenie, stan, ..."""
    kroki = sciezka.split()
    stan = stan_konta(driver)
    assert stan == kroki[0], f"start: jest {stan}"
    for i in range(1, len(kroki), 2):
        ZDARZENIA[kroki[i]](driver)
        stan = stan_konta(driver)
        dotad = " ".join(kroki[:i + 2])   # pokaże, który krok padł
        assert stan == kroki[i + 1], f"{dotad}: jest {stan}"
