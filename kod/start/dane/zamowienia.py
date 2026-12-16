"""Zamówienia jana po resecie bazy i model ich cyklu życia."""
# stan -> numer zamówienia jana po install.php?reset=1
ID_W_STANIE = {"NEW": 1, "PAID": 2, "SHIPPED": 3, "DELIVERED": 4,
               "CANCELLED": 5}
NAZWY = {"NEW": "Nowe", "PAID": "Opłacone", "SHIPPED": "Wysłane",
         "DELIVERED": "Dostarczone", "CANCELLED": "Anulowane"}

STANY = list(ID_W_STANIE)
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
