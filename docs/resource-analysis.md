# Analiza zasobów — ZGRANI

*Stan: 13.12.2026. Procedura: `resource-analysis`. **Plan autorki: budowa MVP w 5 tygodni z pomocą AI**, co oznacza ok. 19–20 h tygodniowo. Budżet autorki nie został podany.*

## 1. Preflight

| Pytanie | Odpowiedź |
|---|---|
| Ile godzin tygodniowo? | wynika z planu: ok. 19–20 h w czasie budowy (5 tygodni); do potwierdzenia przez autorkę |
| Budżet miesięczny? | brak danych (założenie: pilotaż ok. 0–20 zł) |
| Termin? | dokumentacja: do ok. 20.12.2026; termin aplikacji: brak danych |
| Zespół | 1 osoba (autorka) + asystent AI |

## 2. Audyt czasu (osobo-dni, 1 dzień = 8 h)

| Etap | h | Osobo-dni |
|---|---|---|
| Walidacja przed budową: eksperymenty E1–E6 z [gtm-strategy.md](gtm-strategy.md) (10 + 15 + 4 + 15 + 4 + 3 h) | 51 | 6,4 |
| MVP (Tier 1 z [mvp-scoping.md](mvp-scoping.md), z pomocą AI) | 95 | 11,9 |
| Bufor 20% na MVP | 19 | 2,4 |
| Utrzymanie i obsługa w pilotażu (2 h tygodniowo × 8 tygodni) | 16 | 2 |
| **Razem** | **181** | **22,6** |

**Kalendarz:** walidacja ok. 6–8 tygodni (rozmowy i miesiąc concierge, głównie czekanie na ekipy, kilka godzin tygodniowo), potem **budowa MVP 5 tygodni** po ok. 19–23 h (z buforem). Wariant bez pomocy AI (180 h) przy tym samym tempie zająłby ok. 9–10 tygodni. Jeśli tygodniowo wyjdzie mniej czasu, cięcia z [mvp-scoping.md](mvp-scoping.md) skracają budowę do ok. 75–80 h. Szczegóły: [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv).

## 3. Audyt budżetu

| Pozycja | Pilotaż | Po pilotażu (założenie) |
|---|---|---|
| Hosting (Vercel) | 0 zł (plan darmowy, do sprawdzenia warunki komercyjne) | część z ok. 85 zł |
| Baza i logowanie (Supabase) | 0 zł (plan darmowy) | część z ok. 85 zł |
| API Claude (Haiku 5.5) | kilka zł miesięcznie, limit 20 zł | ok. 0,12 zł na aktywną ekipę |
| Domena | brak danych (opcjonalnie w pilotażu) | w kosztach stałych |
| Narzędzia do treści | 0 zł (telefon, darmowe edytory) | — |
| **Koszt pracy autorki** | brak danych (nie wyceniono) | — |

## 4. Integracje zewnętrzne

| Integracja | Cel | Krytyczna dla MVP? | Ryzyko |
|---|---|---|---|
| Supabase | baza, logowanie | tak | zmiana warunków planu darmowego |
| Vercel | hosting | tak | jw. |
| API Claude | Łowca pomysłów | tak (wymóg projektu) | koszt, limity |
| Ręczny katalog wydarzeń i ofert w Szczecinie | źródło propozycji Łowcy obok rolek ekipy | tak, w małej skali (prowadzi autorka) | czas na aktualizację, nieaktualne wydarzenia |
| oEmbed TikToka | podgląd rolek | nie (link i notatka wystarczą) | zmiana zasad |
| oEmbed Instagrama | podgląd rolek | nie | wymaga tokenu Meta |
| Program partnerski platformy biletowej | link i prowizja | nie dla użytkownika, tak dla przychodu | warunki nieznane |
| Pliki .ics | eksport do kalendarza | tak (prosta) | brak |

## 5. Macierz priorytetów (wartość × trudność)

| Element | Wartość (1–5) | Trudność (1–5) | Priorytet |
|---|---|---|---|
| Tablica pomysłów | 5 | 3 | 1 |
| Termin z wyborem | 5 | 3 | 2 |
| Dołączanie bez konta | 5 | 3 | 3 |
| Głosowanie | 4 | 2 | 4 |
| Eksport .ics | 3 | 1 | 5 |
| Łowca (agent) | 3 | 4 | 6 (wymóg projektu) |
| Link partnera | 2 dla użytkownika, 5 dla przychodu | 1 | 7 |

## 6. Estymacje i alokacja

Najpierw walidacja (5 osobo-dni), potem rdzeń w kolejności macierzy, agent po działającym rdzeniu, na końcu link partnera i testy E2E.

## 7. Ryzyka i mitigacje

| # | Ryzyko | Mitigacja |
|---|---|---|
| R1 | 5 tygodni okaże się za mało (nauka technologii, błędy w kodzie z AI) | najpierw rdzeń, agent na końcu; cięcia z [mvp-scoping.md](mvp-scoping.md) |
| R2 | Koszt AI wymyka się spod kontroli | limit wydatków i limit uruchomień na ekipę |
| R3 | Brak partnera | aplikacja działa bez biletów; przychód odkładamy |
| R4 | Concierge pokazuje brak powrotów | bramka: nie budujemy, zmieniamy kierunek |
| R5 | Plany darmowe zabraniają użycia komercyjnego | przejście na płatne dopiero przy przychodzie |

## 8. Plan krótkoterminowy (30/60/90 dni od akceptacji opisu)

- **30 dni:** 10 rozmów, start concierge, zapytania do partnerów, pierwsze treści.
- **60 dni:** koniec concierge, decyzja na bramce, ponowne `kill-the-idea` i ICE.
- **90 dni:** jeśli bramka spełniona: start 5-tygodniowej budowy MVP (tydzień 1: konto, ekipa, tablica; 2: głosowanie i termin; 3: dołączanie bez konta, lista, .ics; 4: Łowca; 5: link partnera, testy, wdrożenie).

## 9. Checklista MVP-Ready

- [ ] Potwierdzone ok. 19–20 h tygodniowo na 5 tygodni budowy i budżet
- [ ] Bramka przed budową spełniona
- [ ] Limit wydatków na API
- [ ] Plan cięć na wypadek opóźnień

## 10. Deliverables

Ten dokument oraz arkusz [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv).

## [RISKS]

- Wszystkie godziny są szacunkiem; brak pomiaru tempa pracy autorki. Wariant z pomocą AI jest optymistyczny.
- Czas autorki nie jest wyceniony, więc projekt wygląda taniej, niż jest.

## Następny krok

[gtm-strategy.md](gtm-strategy.md).

**Kluczowe pytanie:** czy autorka ma przez 5 tygodni budowy ok. 20 godzin tygodniowo, czy trzeba od razu zaplanować cięcia?
