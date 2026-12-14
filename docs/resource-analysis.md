# Analiza zasobów — ZGRANI

*Stan: 14.12.2026. Procedura: `resource-analysis`. **Decyzja autorki (14.12.2026): plan „9 tygodni”, budowa MVP w ok. 9 tygodni po ok. 18 h tygodniowo** (autorka ma 8–9 tygodni). Budżet autorki nie został podany.*

## 1. Preflight

| Pytanie | Odpowiedź |
|---|---|
| Ile godzin tygodniowo? | ok. 18 h w czasie budowy (9 tygodni), według deklaracji autorki o 8–9 tygodniach |
| Budżet miesięczny? | brak danych (założenie: pilotaż ok. 0–20 zł) |
| Termin? | dokumentacja: do ok. 20.12.2026; termin aplikacji: brak danych |
| Zespół | 1 osoba (autorka) + asystent AI |

## 2. Audyt czasu (osobo-dni, 1 dzień = 8 h)

| Etap | h | Osobo-dni |
|---|---|---|
| Walidacja przed budową: eksperymenty E1–E6 z [gtm-strategy.md](gtm-strategy.md) (10 + 15 + 4 + 15 + 4 + 3 h) | 51 | 6,4 |
| MVP (Tier 1, plan „9 tygodni” z [mvp-scoping.md](mvp-scoping.md), z pomocą AI) | 159 | 19,9 |
| Bufor 20% na MVP | 31,8 | 4,0 |
| Utrzymanie i obsługa w pilotażu (2 h tygodniowo × 8 tygodni) | 16 | 2 |
| **Razem: walidacja + MVP + bufor + pilotaż** | **257,8** | **32,2** |

**Wariant bez asystenta AI:** 274 h MVP + 68,5 h bufora (25%) + 51 h walidacji + 16 h utrzymania = **409,5 h / 51,2 osobo-dnia**.

### Harmonogram MVP (plan „9 tygodni”) tydzień po tygodniu

Szacunek planistyczny przy pracy z pomocą AI; sumuje się do 159 h. Bufor (31,8 h) jest osobny: można go rozłożyć na tygodnie albo dodać 1–2 tygodnie na końcu.

| Tydzień budowy | Zakres | Godziny |
|---|---|---:|
| 1 | Schemat danych, konto organizatora, ekipy, dołączanie z linku bez konta | 17 |
| 2 | Tablica i kafelek: pola, data ważności, licznik, archiwum, „Kończy się wkrótce” | 18 |
| 3 | Udostępnianie: wklejenie linku, Android (Web Share Target), Skrót iOS, wybór ekipy, „Moje pomysły” | 17 |
| 4 | Rozpakowywacz: wynik strukturalny, pytanie przy niepewności, korekta pól, daty bez roku | 17 |
| 5 | Głosowanie, lista osób i „Podziel zakupy”, link partnera | 17 |
| 6 | Dostępność, wstępny termin w kalendarzu ekipy, zatwierdzanie, .ics po zgodzie | 18 |
| 7 | Łowca: pętla narzędzi (rolki, katalog, dostępność), 3 propozycje, oznaczanie partnerów | 18 |
| 8 | Zwiadowca lite: 1 źródło, przycisk uruchomienia, deduplikacja, panel akceptacji | 17 |
| 9 | Testy urządzeń, prywatność, wdrożenie, poprawki | 20 |
| **Razem** |  | **159** |

Kolejność daje działającą aplikację po 6 tygodniach (bez agentów), więc w razie opóźnienia agenci i Zwiadowca nie blokują reszty. Walidacja przed budową nadal wymaga ok. 6–8 tygodni kalendarzowych. Lista cięć na wypadek opóźnień: [mvp-scoping.md](mvp-scoping.md). Szczegóły godzin: [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv).

## 3. Audyt budżetu

| Pozycja | Pilotaż | Po pilotażu (założenie) |
|---|---|---|
| Hosting (Vercel) | 0 zł (plan darmowy, do sprawdzenia warunki komercyjne) | część z ok. 85 zł |
| Baza i logowanie (Supabase) | 0 zł (plan darmowy) | część z ok. 85 zł |
| API Claude (Haiku 5.5) | kilka zł miesięcznie, limit 20 zł | ok. 0,12 zł na aktywną ekipę (założenie dla dotychczasowych wywołań Łowcy; koszt Rozpakowywacza i tokenów Zwiadowcy: brak danych) |
| Domena | brak danych (opcjonalnie w pilotażu) | w kosztach stałych |
| Narzędzia do treści | 0 zł (telefon, darmowe edytory) | — |
| Wyszukiwanie Zwiadowcy | założenie: 3 zapytania na uruchomienie × 1 uruchomienie (przyciskiem) tygodniowo; 10 USD/1000 zapytań wg przekazanego cennika | ok. 0,48 zł na 4 tygodnie (12 zapytań, założony kurs 4 zł/USD); tokeny modelu Zwiadowcy i aktualna stawka: brak danych/do sprawdzenia |
| **Koszt pracy autorki** | brak danych (nie wyceniono) | — |

## 4. Integracje zewnętrzne

| Integracja | Cel | Krytyczna dla MVP? | Ryzyko |
|---|---|---|---|
| Supabase | baza, logowanie | tak | zmiana warunków planu darmowego |
| Vercel | hosting | tak | jw. |
| API Claude | Łowca, Rozpakowywacz; Zwiadowca może wymagać przetwarzania opisów | tak (Łowca jest wymogiem projektu) | koszt, limity; tokeny Zwiadowcy: brak danych |
| Źródło Zwiadowcy | 1 publiczne źródło wydarzeń w Szczecinie, uruchamiane przez autorkę raz w tygodniu; wpisy czekają na akceptację | tak; konkretne źródło i metoda dostępu do sprawdzenia | warunki źródeł, limity, zmiany stron; nie zakładamy scrapingu |
| Zadanie cykliczne | automatyczne uruchamianie Zwiadowcy | nie (Tier 2; w MVP przycisk) | scheduler, ponowienia, logi i limity kosztów |
| oEmbed TikToka | podgląd rolek | nie (link i notatka wystarczą) | zmiana zasad |
| oEmbed Instagrama | podgląd rolek | nie | wymaga tokenu Meta |
| Web Share Target (Android/PWA) | przekazanie linku do ZGRANI z menu Udostępnij | tak; wklejenie linku to fallback | obsługa PWA/przeglądarki do testu |
| Skrót iOS | przyjęcie linku przez menu Udostępnij i przekazanie do ZGRANI | tak; wklejenie linku to fallback | konfiguracja i działanie Skrótu do testu na urządzeniu |
| Program partnerski platformy biletowej | link i prowizja | nie dla użytkownika, tak dla przychodu | warunki nieznane |
| Kalendarz ekipy + .ics | wstępny wpis w ZGRANI, zatwierdzenie, potem indywidualny eksport | tak | remis/quorum w trybie większości, strefy czasowe, prywatność |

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

Najpierw walidacja (6,4 osobo-dnia), potem rdzeń; najpierw dostępność i uprawnienia, następnie pozyskiwanie i moderacja katalogu, agenci, share integrations oraz testy E2E. Zwiadowca publikuje wyłącznie po akceptacji autorki.

## 7. Ryzyka i mitigacje

| # | Ryzyko | Mitigacja |
|---|---|---|
| R1 | 9 tygodni okaże się za mało (nauka technologii, błędy w kodzie z AI) | rdzeń najpierw, agenci na końcu; bufor 31,8 h; cięcia z [mvp-scoping.md](mvp-scoping.md) |
| R2 | Koszt AI wymyka się spod kontroli | limit wydatków i limit uruchomień na ekipę |
| R3 | Brak partnera | aplikacja działa bez biletów; przychód odkładamy |
| R4 | Concierge pokazuje brak powrotów | bramka: nie budujemy, zmieniamy kierunek |
| R5 | Plany darmowe zabraniają użycia komercyjnego | przejście na płatne dopiero przy przychodzie |

## 8. Plan krótkoterminowy (30/60/90 dni od akceptacji opisu)

- **30 dni:** 10 rozmów, start concierge, zapytania do partnerów i pierwsze treści.
- **60 dni:** koniec concierge, decyzja na bramce, ponowne `kill-the-idea` i ICE.
- **Po bramce:** budowa MVP (plan „9 tygodni”) przez ok. 9 tygodni po ok. 18 h, według tabeli tygodniowej powyżej; z buforem do ok. 10–11 tygodni.

## 9. Checklista MVP-Ready

- [x] Czas autorki: 8–9 tygodni (ok. 18 h tygodniowo); [ ] budżet
- [ ] Bramka przed budową spełniona
- [ ] Limit wydatków na API
- [x] Decyzja autorki: plan „9 tygodni” (159 h z AI)
- [ ] Źródło Zwiadowcy i sposób dostępu zatwierdzone; cennik i koszt tokenów sprawdzone
- [ ] Plan cięć i bufor zatwierdzone przed rozpoczęciem budowy

## 10. Deliverables

Ten dokument oraz arkusz [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv).

## [RISKS]

- Wszystkie godziny są szacunkiem; brak pomiaru tempa pracy autorki. Wariant z pomocą AI jest optymistyczny.
- Czas autorki nie jest wyceniony, więc projekt wygląda taniej, niż jest.
- Harmonogram planu „9 tygodni” to 159 h bez bufora i 190,8 h z buforem 20%; tydzień 9 (20 h) jest najbardziej napięty.
- Źródła publiczne, dopuszczalny sposób odczytu i stabilność treści nie są potwierdzone; nie należy zakładać scrapingu.
- Koszt 0,48 zł/4 tygodnie dotyczy wyłącznie założonych zapytań wyszukiwania; zużycie tokenów modelu i czas ręcznej akceptacji: brak danych.
- Web Share Target i Skrót iOS wymagają sprawdzenia na urządzeniach docelowych; wklejenie linku pozostaje ścieżką awaryjną.
- Błędne daty, duplikaty lub wynik Zwiadowcy mogą wymagać ręcznej obsługi.

## Następny krok

[gtm-strategy.md](gtm-strategy.md).

**Kluczowe pytanie:** czy realne tempo w pierwszych 3 tygodniach budowy potwierdzi ok. 18 h pracy tygodniowo przy tym zakresie?
