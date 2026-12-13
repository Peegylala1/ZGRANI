# Ekonomia ZGRANI: rachunek kosztów AI, marży i progu opłacalności.
# Uruchomienie: python3 ekonomia.py
#
# Ceny tokenów i wyszukiwania pochodzą z cenników sprawdzonych 28.11.2026
# (https://docs.claude.com/en/docs/about-claude/pricing).
# KURS, KOSZTY STAŁE, OPŁATA PŁATNICZA I UŻYCIE to ZAŁOŻENIA do podmiany na pomiar.
import math

ZL_ZA_USD = 4.0            # założenie (kurs do sprawdzenia)
CENA_ZL = 30.0             # Plus: abonament za ekipę miesięcznie
SEARCH = 10 / 1000         # $ za jedno wyszukiwanie w sieci (faza B)
MODELE = {                 # $ za 1 mln tokenów: (wejście, wyjście)
    "Haiku 5.5": (0.10, 0.50),
    "Sonnet 5.5": (2.00, 10.00),
}
STALE_ZL = 85.0            # hosting 80 zł + domena 5 zł (założenie)
POGODA_ZL = 29 * ZL_ZA_USD # licencja komercyjna pogody, faza B (do potwierdzenia)

# Założenia użycia (limity planu Plus, na ekipę na miesiąc)
LOWCA_RUNS, STRAZNIK_RUNS, PLANB_RUNS = 12, 30, 12
LOWCA_IN, LOWCA_OUT = 15000, 1000    # ostrożnie: wyniki wyszukiwania liczą się jako wejście
STRAZ_IN, STRAZ_OUT = 1500, 500
PLANB_IN, PLANB_OUT = 15000, 1000    # założenie ostrożne: jak Łowca, 1 wyszukiwanie
FREE_RUNS = 3                        # limit Free: 3 uruchomienia Copilota miesięcznie (liczymy jako Łowca = najdroższy)

# Opłata płatnicza: dwa warianty
def oplata_zalozona(cena):   # 1,5% + 1 zł (stawka z serwisu zewnętrznego, do potwierdzenia u operatora)
    return 0.015 * cena + 1.0
def oplata_szablon(cena):    # 2,9% + $0,30 (stawka cytowana w szablonie monetyzacji wykładowcy)
    return 0.029 * cena + 0.30 * ZL_ZA_USD

def run(model, tok_in, tok_out, searches):
    i, o = MODELE[model]
    return tok_in * i / 1e6 + tok_out * o / 1e6 + searches * SEARCH

def ai_mvp(model):
    """MVP: Łowca bez wyszukiwania w sieci, Strażnik; bez Planu B."""
    return LOWCA_RUNS * run(model, LOWCA_IN, LOWCA_OUT, 0) + STRAZNIK_RUNS * run(model, STRAZ_IN, STRAZ_OUT, 0)

def ai_pelna(model, szukan_lowca):
    """Faza B: Łowca z wyszukiwaniem, Plan B z 1 wyszukiwaniem, Strażnik."""
    return (LOWCA_RUNS * run(model, LOWCA_IN, LOWCA_OUT, szukan_lowca)
            + PLANB_RUNS * run(model, PLANB_IN, PLANB_OUT, 1)
            + STRAZNIK_RUNS * run(model, STRAZ_IN, STRAZ_OUT, 0))

def free_ekipa(model, szukan_lowca):
    """Koszt ekipy na Free przy wyczerpanym limicie (3 uruchomienia, liczone jak Łowca)."""
    return FREE_RUNS * run(model, LOWCA_IN, LOWCA_OUT, szukan_lowca)

print("== Koszt jednostkowy jednego uruchomienia ($) ==")
for m in MODELE:
    print(f"{m:10s} Łowca bez wyszukiwania {run(m, LOWCA_IN, LOWCA_OUT, 0):.4f} | z 1 wyszukiwaniem {run(m, LOWCA_IN, LOWCA_OUT, 1):.4f} | "
          f"z 2 {run(m, LOWCA_IN, LOWCA_OUT, 2):.4f} | Strażnik {run(m, STRAZ_IN, STRAZ_OUT, 0):.5f} | Plan B (1 wysz.) {run(m, PLANB_IN, PLANB_OUT, 1):.4f}")

print("\n== Koszt AI na ekipę Plus / miesiąc, limity wyczerpane ==")
wyniki = {}
for m in MODELE:
    mv = ai_mvp(m) * ZL_ZA_USD
    p1 = ai_pelna(m, 1) * ZL_ZA_USD
    p2 = ai_pelna(m, 2) * ZL_ZA_USD
    wyniki[m] = (mv, p1, p2)
    print(f"{m:10s} MVP (Łowca bez wyszukiwania + Strażnik): {mv:.2f} zł | faza B (1 wysz. w Łowcy): {p1:.2f} zł | faza B (2 wysz.): {p2:.2f} zł")

print("\n== Koszt ekipy na planie Free przy wyczerpanym limicie (3 uruchomienia) ==")
for m in MODELE:
    print(f"{m:10s} MVP: {free_ekipa(m,0)*ZL_ZA_USD:.2f} zł | z 1 wyszukiwaniem: {free_ekipa(m,1)*ZL_ZA_USD:.2f} zł | z 2: {free_ekipa(m,2)*ZL_ZA_USD:.2f} zł")

print("\n== Marża z jednej płacącej ekipy (30 zł) i próg opłacalności ==")
print(f"Opłata założona (1,5% + 1 zł): {oplata_zalozona(CENA_ZL):.2f} zł | opłata wg szablonu (2,9% + $0,30): {oplata_szablon(CENA_ZL):.2f} zł")
print(f"{'wariant':44s} {'marża':>7s} {'próg (85 zł)':>13s} {'próg (+pogoda)':>15s}")
for m in MODELE:
    mv, p1, p2 = wyniki[m]
    for nazwa, ai, pogoda in (("MVP", mv, False), ("faza B, 1 wyszukiwanie", p1, True), ("faza B, 2 wyszukiwania", p2, True)):
        marza = CENA_ZL - ai - oplata_zalozona(CENA_ZL)
        prog = math.ceil(STALE_ZL / marza)
        prog_pogoda = math.ceil((STALE_ZL + POGODA_ZL) / marza) if pogoda else None
        pp = f"{prog_pogoda}" if prog_pogoda else "-"
        print(f"{m + ', ' + nazwa:44s} {marza:7.2f} {prog:13d} {pp:>15s}")
# wrażliwość na opłatę z szablonu (Haiku, faza B, 1 wyszukiwanie)
marza_szablon = CENA_ZL - wyniki['Haiku 5.5'][1] - oplata_szablon(CENA_ZL)
print(f"\nWrażliwość: Haiku, faza B, opłata wg szablonu: marża {marza_szablon:.2f} zł, próg {math.ceil(STALE_ZL/marza_szablon)} ekip (bez pogody)")

print("\n== Wpływ ekip na planie Free (każda zużywa cały limit) na próg opłacalności ==")
print("Koszt zmienny Free dodaje się do kosztów stałych. Sonnet, faza B (1 wyszukiwanie), marża z Plus liczona jak wyżej.")
marza_s = CENA_ZL - wyniki['Sonnet 5.5'][1] - oplata_zalozona(CENA_ZL)
for F in (0, 50, 200, 500):
    koszt_free = F * free_ekipa('Sonnet 5.5', 1) * ZL_ZA_USD
    print(f"F={F:3d} ekip Free: dodatkowy koszt {koszt_free:6.1f} zł/mies. -> próg {math.ceil((STALE_ZL + koszt_free)/marza_s)} płacących ekip (bez pogody)")

print("\n== Skala: N płacących ekip, wariant Haiku, faza B (1 wyszukiwanie), przed kosztami stałymi i podatkiem ==")
marza_h = CENA_ZL - wyniki['Haiku 5.5'][1] - oplata_zalozona(CENA_ZL)
for n in (4, 10, 50, 120):
    print(f"{n:3d} ekip: przychód {n*CENA_ZL:5.0f} zł, AI+płatności {n*(CENA_ZL-marza_h):4.0f} zł, zostaje {n*marza_h:6.0f} zł")

print("\n== Limit działalności nierejestrowanej 2026 (według serwisów poradnikowych, do sprawdzenia) ==")
limit_kw = 10813.50
print(f"limit {limit_kw:.2f} zł na kwartał = {limit_kw/(CENA_ZL*3):.0f} płacących ekip przez cały kwartał")

print("\n== Hosting względem czerwonej linii z mvp-scoping (<$20 miesięcznie) ==")
print(f"hosting 80 zł = ${80/ZL_ZA_USD:.2f}; z domeną 85 zł = ${STALE_ZL/ZL_ZA_USD:.2f}")

print("\n== Cena na osobę ==")
for n in (4, 6, 8, 12):
    print(f"ekipa {n} osób: {CENA_ZL/n:.2f} zł/os./mies.")

print("\n== Plan roczny: 2 miesiące gratis ==")
print(f"{CENA_ZL*10:.0f} zł za rok = {CENA_ZL*10/12:.2f} zł/mies.")
