# ICP Persona — ZGRANI

*Stan: 29.11.2026. **Cały dokument to hipotezy.** Nie przeprowadzono żadnej rozmowy z użytkownikiem (0 z 10 wymaganych Job Snapshotów), więc wszystkie oceny Confidence są niskie (opinia, nie obserwacja).*

## Wejścia

- **Produkt:** ZGRANI, jedno miejsce na „co, kiedy i kto" dla ekipy znajomych, z Copilotem AI ([opis-projektu.md](opis-projektu.md)).
- **Etap:** Idea / przed MVP.
- **Wyniki `competitor-audit`:** produkt jest w zatłoczonej kategorii; przewaga musi być w zakresie i kontekście ([competitor-audit.md](competitor-audit.md)).

## Wstępny ICP (3 zdania)

Osoba pełnoletnia, 20–35 lat (hipoteza), która w swoim otoczeniu zwykle zbiera ludzi na spotkania i dlatego ponosi koszt organizacji (pytanie o termin, dopytywanie, szukanie pomysłów). Rola: nieformalny organizator ekipy 4–8 osób. Budżet: prywatny, niewielki; decyzja o płatności indywidualna i impulsywna (poniżej 100 zł miesięcznie).

## ICP Card

- **Kto:** nieformalny organizator ekipy znajomych (4–8 osób), pełnoletni, korzysta z telefonu, jest aktywny w komunikatorach.
- **Co:** zamienić „trzeba się kiedyś spotkać" w zapisany termin z potwierdzoną ekipą.
- **Ból:** ganianie ludzi po czatach, brak odpowiedzi od części osób, „nie wiemy, co robić".
- **Decision Criteria (hipoteza):** czy to naprawdę szybsze niż czat, czy nikt nie musi zakładać konta, czy działa po polsku, ile kosztuje.

**Uczestnik** (drugi użytkownik, nie płatnik): pozostałe osoby w ekipie. Nie podejmują decyzji o zakupie, ale decydują o tym, czy aplikacja w ogóle zadziała.

## Problem Matrix

Priority = Impact × Confidence × Ease (skala 0–1000, bez dzielenia, wg szablonu tej procedury). Confidence 1 = opinia, 10 = telemetria.

| # | Problem | Trigger | Value (hipoteza) | Current Solution | I | C | E | Priority | Suggested experiment |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Zbyt dużo wiadomości, żeby ustalić jeden termin | każda próba umówienia ekipy | czas organizatora, brak danych o skali | czat grupowy, ankiety w komunikatorze, Doodle, When2meet | 7 | 4 | 8 | **224** | wywiady: ile wiadomości i ile czasu |
| 2 | Część osób nie odpowiada | tuż przed terminem | spotkanie się nie odbywa lub jest w mniejszym składzie | ręczne przypominanie | 8 | 4 | 6 | **192** | wywiady + pilotaż: odsetek odpowiedzi bez przypomnienia |
| 3 | „Nie wiemy, co robić" | planowanie aktywności | brak danych | pomysły z głowy, wyszukiwarka, zapisane posty | 6 | 3 | 5 | **90** | test jakości Łowcy (20 zestawów) |
| 4 | Pomysły z TikToka i Instagrama giną | zapisanie posta bez dalszego ciągu | brak danych | zapisane posty, zrzuty ekranu | 5 | 3 | 5 | **75** | wywiady: gdzie zapisują pomysły |
| 5 | Plany rozproszone po kalendarzach | kilka ekip, kilka kalendarzy | brak danych | kalendarz telefonu | 4 | 3 | 7 | **84** | wywiady |
| 6 | Rozliczanie, kto ile wydał (faza C) | po wspólnym wyjściu | brak danych | aplikacje do rozliczeń | 6 | 3 | 4 | **72** | wywiady |
| 7 | Pamięć ekipy: co robiliśmy ostatnio | wybór nowej aktywności | brak danych | pamięć uczestników | 5 | 2 | 6 | **60** | wywiady |

**Core Problem do natychmiastowego testu:** nr 1 i 2 razem, czyli „ustalić termin bez ganiania ludzi". To jest zadanie, które konkurenci już obsługują (patrz [competitor-audit.md](competitor-audit.md)), więc pytanie nie brzmi „czy jest problem", tylko **„dlaczego dotychczasowe narzędzia nie wystarczają"**. Problemy 3–4 to różnicowanie ZGRANI.

## Interview Script (7 pytań + 2 dodatkowe dla ZGRANI)

Pytania 1–7 z szablonu, dostosowane. Każda rozmowa 15–20 min. Pytaj o **ostatni raz**, a nie o to, co „by zrobił".

1. Opowiedz o ostatnim razie, kiedy umawiałeś/aś ekipę na spotkanie.
2. Co dokładnie robiłeś/aś krok po kroku? (Current solution: czat, ankieta, kalendarz?)
3. Co w tym procesie było najbardziej frustrujące?
4. Jak poznasz, że to się udało? (Desired outcome)
5. Ile czasu i wiadomości to zajęło? (Value)
6. Czego użyłeś/aś do wyboru terminu i co Ci w tym nie pasuje? Czy płaciłeś/aś kiedyś za coś takiego? (Alternatives i Willingness-to-pay: najpierw zapytaj o obecne narzędzia, dopiero potem o cenę)
7. Co byś zapłacił/a za prostsze rozwiązanie i w jakiej formie: miesięcznie, za wydarzenie czy raz? (Willingness-to-pay; **nie podawaj ceny 30 zł jako pierwszej**, żeby jej nie zakotwiczać)

Dodatkowe dla ZGRANI:

8. Czy Twoi znajomi założyliby konto w aplikacji, żeby zagłosować na termin? Co by ich zniechęciło?
9. Kto w ekipie zwykle by za to zapłacił i dlaczego akurat on/ona?

**Kogo pytać:** osoby, które realnie organizują spotkania ekip. Unikaj samych znajomych, którzy powiedzą „super pomysł" z uprzejmości (odpowiedź uprzejma to nie dowód popytu).

## Szybkie eksperymenty (priorytetyzowane)

1. 5–10 rozmów z targetem (potwierdzenie bólu i metryk wartości).
2. Landing page z listą oczekujących i trzema wariantami ceny (komunikat i willingness-to-pay).
3. Concierge: ręcznie obsłużyć 3 ekipy (arkusz zamiast aplikacji) i zmierzyć, czy mierzalny ból się zmniejsza.
4. Mały test płatnej reklamy: odradzam na tym etapie (przychód z ekipy najwyżej 30 zł miesięcznie, retencja nieznana, patrz [kill-the-idea.md](kill-the-idea.md), Distribution Hell).

## Checklista końcowa

- [x] 1-stronicowa karta ICP (hipoteza)
- [ ] 5–10 Job Snapshotów (**0 zebranych**)
- [x] Problem Matrix z priorytetami (hipotezy, Confidence ≤ 4)
- [x] Propozycje szybkich eksperymentów
- [x] Zapisany następny krok

## [RISKS]

- **Wszystko oparte na hipotezach.** Confidence 2–4 odzwierciedla brak danych.
- **Pułapka uprzejmości:** znajomi pytani o pomysł rzadko mówią „nie". Rozmowy muszą dotyczyć przeszłego zachowania.
- **Mylenie płatnika z użytkownikiem:** płaci jedna osoba, a korzysta cała ekipa.
- **Wiek:** ekipy mogą mieć osoby poniżej 18 lat, co wymaga decyzji prawnych (16+ użytkownik, 18+ płatnik; do sprawdzenia).

## Następny krok

`job-to-be-done` i rozmowy discovery (skrypt powyżej), potem `gtm-strategy`. **Kluczowe pytanie:** komu konkretnie z Twojego otoczenia możesz napisać dziś, żeby umówić pierwszą rozmowę?
