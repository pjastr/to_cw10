# Ćwiczenia 10a – pliki startowe

Skopiuj **całą zawartość** tego folderu do projektu PyCharm, z zachowaniem
struktury folderów, i zainstaluj biblioteki: `pip install -r requirements.txt`.

| Folder / plik | Co zawiera |
|---|---|
| `pytest.ini`, `conftest.py`, `konfiguracja.py` | gotowe: konfiguracja pytest, opcje `--headless` i `--base-url`, fixture `driver` |
| `stare/` | kod z ćw. 8a i 9a – działa, uruchom: `pytest stare` |
| `pages/` | obiekty stron – uzupełniasz miejsca `TODO` (część B instrukcji) |
| `dane/` | gotowe dane testowe: tablica decyzyjna, konta, model zamówień |
| `tests/` | tu przenosisz testy ze `stare/` i przepisujesz je na POM (część C) |

Wymagania: działający XAMPP (Apache + MySQL) i SklepTO pod adresem
`http://localhost/sklepto`. Inny adres: `pytest --base-url http://localhost:8080/sklepto`
(stary kod czyta adres ze zmiennej `SKLEPTO_URL`).
