"""Pełna tablica decyzyjna kalkulatora (reguły R-1 i R-2).

Warunki: W1 karta stałego klienta, W2 wartość >= 200,00 zł,
W3 poprawny kod STUDENT10. Dostawa zawsze: kurier (15,00 zł).
"""
KOD = "STUDENT10"

TABLICA = [
    # wartość  karta  kod   rabat  dostawa  do zapłaty
    ("250.00", True,  KOD, "15%", "0.00",  "212.50"),  # R1 T T T
    ("250.00", True,  "",  "10%", "0.00",  "225.00"),  # R2 T T N
    ("100.00", True,  KOD, "15%", "0.00",  "85.00"),   # R3 T N T
    ("100.00", True,  "",  "10%", "0.00",  "90.00"),   # R4 T N N
    ("250.00", False, KOD, "10%", "0.00",  "225.00"),  # R5 N T T
    ("250.00", False, "",  "0%",  "0.00",  "250.00"),  # R6 N T N
    ("100.00", False, KOD, "10%", "15.00", "105.00"),  # R7 N N T
    ("100.00", False, "",  "0%",  "15.00", "115.00"),  # R8 N N N
]
NAZWY = "wartosc, karta, kod, rabat, dostawa, zaplata"
IDS = [f"R{i}" for i in range(1, len(TABLICA) + 1)]
