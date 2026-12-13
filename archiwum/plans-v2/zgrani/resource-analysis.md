# Resource Analysis — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Koszty AI pochodzą z cenników sprawdzonych 28.11.2026 i ze skryptu `ekonomia.py` w tym folderze; pełne założenia: [zalozenia-kosztow.md](zalozenia-kosztow.md). Kurs (4,0 zł za dolara), hosting, domena i opłata płatnicza to **założenia do podmiany**. Godziny pochodzą z [mvp-scoping.md](mvp-scoping.md) (szacunek dla doświadczonego dewelopera, niezmierzony). Arkusz osobo-dni i budżetu: [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv).*

## 1. Preflight

- **Produkt:** ekipa ustala co, kiedy i kto, z Copilotem AI ([opis-projektu.md](opis-projektu.md)).
- **Stage:** Idea → MVP.
- **Horyzont planowania:** 30 / 90 / 180 dni.
- **Zasoby:** 1 osoba (początkująca, z asystentem AI). **Brak danych:** godziny tygodniowo, budżet własny, termin oddania.
- **Cel audytu:** czy MVP z progami pilotażu jest wykonalne i ile kosztuje.

## 2. Audyt czasu (osobo-dni)

Godziny z mapy MVP, wariant pełny W3 (200 h). 1 osobo-dzień = 8 h.

| Kategoria | MVP (min.) | PMF (opt., Tier 2) | Uwagi |
|---|---|---|---|
| Core development (aktywności, kalendarz, ranking, Strażnik, Łowca, Copilot UI) | 78 h | Plan B + pogoda 16 h, Łowca z wyszukiwaniem 8 h, rytuały 12 h | |
| Integracje (konto, e-mail, płatność, limity AI) | 46 h | `.ics` 8 h, przypomnienia e-mail 12 h | e-mail 6 h dodane po przeglądzie (szacunek) |
| DevOps / Infra (wdrożenie, bezpieczeństwo) | 22 h | | |
| Design & UX (interfejs z prototypu) | 32 h | | prototyp 17 ekranów już jest, ok. 12 ekranów dla MVP (hipoteza) |
| QA (Vitest, Playwright) | 14 h | | |
| Growth & Ops (prywatność, regulamin, strony błędów) | 8 h | landing 6 h, rozmowy ok. 10 h (poza kodem) | |
| Support & Ops po starcie | **2 h tygodniowo (założenie)** | | wcześniej 0 h, co było błędem: `AGENTS.md` każe nie ignorować czasu na support. Liczba jest założeniem do pomiaru, nie danymi |
| **Razem (bez supportu)** | **200 h** | **56 h + ok. 24–40 h (głosowanie gościa, jeśli wchodzi)** | |

- **Bufor ryzyka 25%** (procedura: 20–30%): 200 × 1,25 = **250 h = ok. 31 osobo-dni** (sam MVP bez bufora to 25 osobo-dni).
- **Czas kalendarzowy według wariantu zakresu** (z [mvp-scoping.md](mvp-scoping.md); scenariusze, bo nie znamy dostępnego czasu):

| Wariant | Godziny (z buforem) | 10 h tyg. | 15 h tyg. | 20 h tyg. |
|---|---|---|---|---|
| W0 rdzeń bez AI i płatności | 136 (170) | 13,6 tyg. (17,0) | 9,1 (11,3) | 6,8 (8,5) |
| W1 + Strażnik | 154 (193) | 15,4 (19,3) | 10,3 (12,8) | 7,7 (9,6) |
| W2 + Łowca i Copilot UI | 186 (233) | 18,6 (23,3) | 12,4 (15,5) | 9,3 (11,6) |
| W3 + płatność (tryb testowy) | 200 (250) | 20,0 (25,0) | 13,3 (16,7) | 10,0 (12,5) |

Procedura celuje w 4–8 tygodni. Mieści się w nim tylko W0–W1 przy ok. 20 h tygodniowo (bez bufora). **Termin oddania jest nieznany**, więc nie można ocenić, czy to wystarczy.

## 3. Audyt budżetu

### Miesięczne (założenia)

| Pozycja | Kwota | Uwagi |
|---|---|---|
| Hosting | 80 zł | założenie; zależnie od ADR-006; = $20,00, czyli na granicy czerwonej linii „<$20" |
| Domena | 5 zł | założenie (ok. 60 zł rocznie); razem z hostingiem 85 zł = $21,25, powyżej linii |
| AI na ekipę Plus, **MVP** (Łowca bez wyszukiwania, Strażnik, bez Planu B) | **0,14 zł (Haiku 5.5) do 2,88 zł (Sonnet 5.5)** | patrz zalozenia-kosztow.md §3 |
| AI na ekipę Plus, **faza B** (z wyszukiwaniem i Planem B) | 1,20–1,68 zł (Haiku) do 5,76–6,24 zł (Sonnet) | poza MVP |
| AI na ekipę Free (3 uruchomienia) | 0,02–0,48 zł (MVP), do 0,72 zł (faza B, Sonnet) | poprzednio pominięte |
| Opłata płatnicza | 1,5% + 1 zł (1,45 zł od 30 zł) | stawka z serwisu zewnętrznego, **do potwierdzenia u operatora**; wg szablonu 2,9% + $0,30 = 2,07 zł |
| Pogoda komercyjna (faza B) | ok. $29 ≈ 116 zł | plan ogłoszony, strona z cennikiem nie podaje kwot: **potwierdzić mailem** |
| Wsparcie (support) | czas, nie pieniądze: 2 h tygodniowo | założenie |

Ceny modeli (28.11.2026): Haiku 5.5 $0,10 / $0,50, Sonnet 5.5 $2 / $10 za milion tokenów, wyszukiwanie $10 za 1000. Haiku liczy **wszystkie** tokeny drożej ($0,50 / $2,50), gdy prompt przekracza 100 tys. tokenów; nasze prompty mają ok. 15 tys., więc trzymamy się agregatów, nie całej historii.

### Jednorazowe

**Brak danych** (nie zgaduję kwot): domena za rok z góry, ewentualna rejestracja znaku towarowego (UPRP, EUIPO), konsultacja prawna lub księgowa, ewentualne licencje ikon (pakiet z Figmy: do sprawdzenia). Do uzupełnienia po ustaleniu własnego budżetu.

### Koszty pracy

Szablon każe policzyć koszty pracy. **Brak danych:** projekt zaliczeniowy realizowany własnym czasem (200–250 h), stawka rynkowa tego czasu jest nieznana i nie została tu wyceniona. Przy zakupie czyjegoś czasu: 200–250 h razy stawka kontraktora (brak danych).

### Marketing (pierwsze 3 miesiące)

0 zł planowane (rozmowy, sieć znajomych, organiczne). Płatna reklama nie jest rekomendowana na tym etapie ([gtm-strategy.md](gtm-strategy.md)).

### Sumy

- **Minimalny budżet MVP (3 miesiące, Haiku, 4 ekipy pilotażowe):** koszty stałe 85 zł × 3 = 255 zł plus AI 4 × 0,14 zł × 3 ≈ 2 zł → **ok. 257 zł**. Z Sonnetem: 4 × 2,88 × 3 ≈ 35 zł, razem ok. 290 zł. **Bez kosztów jednorazowych, kosztów pracy i marketingu.**
- **Rozszerzony (6–12 miesięcy):** zależy od liczby ekip; koszty stałe rosną o ok. 116 zł po włączeniu pogody komercyjnej (faza B).

## 4. Integracje zewnętrzne

| Integracja | Krytyczność | Scope i koszt | Czas | Punkty ryzyka |
|---|---|---|---|---|
| API modelu (Anthropic) | **Krytyczna** (wymóg kursu) | klucz po stronie serwera, koszt jak wyżej | w mapie MVP | zmiana cen i modeli, limity, nadużycie |
| Baza i uwierzytelnianie | **Krytyczna** | plan darmowy lub niski | 16 h | warunki planów, backupy |
| Hosting | **Krytyczna** | ok. 80 zł (założenie) | 8 h | użycie komercyjne w planie darmowym |
| E-mail transakcyjny (potwierdzenie, reset hasła) | **Krytyczna** wg szablonu MVP | do sprawdzenia (plan darmowy dostawcy poczty) | 6 h | limity, trafianie do spamu |
| Płatności | Krytyczna wg procedury, opcjonalna do zaliczenia | opłata 1,5% + 1 zł (niepotwierdzona) | 14 h | operator dla osoby bez firmy, VAT |
| oEmbed TikTok i Meta | Opcjonalna | bez klucza | w Łowcy | warunki platform; Instagram tylko jako odnośnik |
| Przypomnienia e-mail (faza B) | Opcjonalna | jak e-mail transakcyjny | 12 h | limity, spam |
| Wyszukiwanie w sieci (narzędzie API) | Opcjonalna, **faza B** | $10 za 1000 | 8 h | obsługa przez Haiku 5.5 do sprawdzenia |
| Pogoda (Open-Meteo, licencja komercyjna) | Nice-to-have, **faza B** | $29 miesięcznie (do potwierdzenia) | 16 h (razem z Planem B) | licencja |
| Geokodowanie (Nominatim) | Nice-to-have, **faza B** | 1 zapytanie/s, cache, atrybucja | w Planie B | limity |

(Poprzednia wersja przypisywała Nominatim do Łowcy, a tech-stack-audit do fazy B; ujednolicone: faza B.)

## 5. Macierz priorytetów

Szablon zapisuje: „wartość biznesowa (1–5) × trudność (1–5) → priorytet", i każe rozdzielić funkcje krytyczne do MVP od tych po starcie. **Poprzednia wersja twierdziła, że procedura nie precyzuje działania, i przyjęła iloraz. To było nieprawdziwe**: szablon podaje iloczyn, tyle że bez wyjaśnienia, jak go czytać. Iloczyn nagradza funkcje trudne (4 × 4 = 16 przewyższa 5 × 2 = 10), co nie ma sensu jako priorytet. Podajemy więc **obie wartości**: iloczyn (jak w szablonie) i iloraz (nasz sposób czytania: wysoka wartość i niska trudność = wysoko).

| Funkcja / integracja | Wartość (1–5) | Trudność (1–5) | Iloczyn (szablon) | Iloraz (nasz) | Kiedy |
|---|---|---|---|---|---|
| Ranking terminu + deklaracje | 5 | 2 | 10 | 2,5 | MVP |
| Strażnik terminów | 4 | 2 | 8 | 2,0 | MVP |
| Eksport `.ics` | 3 | 2 | 6 | 1,5 | po MVP |
| Płatność | 4 | 3 | 12 | 1,3 | MVP w trybie testowym (W3) |
| Głosowanie gościa bez konta | 5 | 4 | 20 | 1,25 | do rozstrzygnięcia |
| Łowca pomysłów | 4 | 4 | 16 | 1,0 | MVP (wymóg kursu, jeśli obowiązuje); warunek: test jakości |
| Pogoda i Plan B | 2 | 3 | 6 | 0,67 | po MVP |

Kolejność według iloczynu (głosowanie gościa, Łowca, płatność) różni się od kolejności według ilorazu (ranking, Strażnik, `.ics`); decyzja o zakresie opiera się na [mvp-scoping.md](mvp-scoping.md), nie na tej tabeli.

## 6. Estymacje i alokacja

- **Zespół:** 1 osoba (autorka), asystent AI do nauki i generowania kodu. Brak designera (prototyp gotowy).
- **Zadania i terminy:** kolejność plasterków z [mvp-scoping.md](mvp-scoping.md); bramka po min. 5 rozmowach discovery przed budową ponad szkielet konta i ekipy (rekomendacja).
- **Bufor:** 25% (ok. 50 h dla W3).

## 7. Ryzyka i mitigacje

| ID | Ryzyko | Wpływ | Prawdop. | Mitigacja |
|---|---|---|---|---|
| R1 | Za mało godzin w tygodniu | Wysoki | Wysokie | wybrać mniejszy wariant (W1), Łowca po pilotażu |
| R2 | Estymata zaniżona (początkująca, bufor 25%) | Wysoki | Wysokie | pomiar po 2 plasterkach, korekta zakresu |
| R3 | Skok kosztu AI | Średni | Niskie | limity na trzech poziomach, twardy limit w Console (min. $25 i 3× koszt przewidywany), alerty 50% i 80% |
| R4 | Warunki hostingu/planu darmowego | Średni | Średnie | sprawdzić przed wyborem (ADR-006) |
| R5 | Brak operatora płatności dla osoby bez firmy | Średni | Średnie | płatności ręczne w pilotażu, decyzja ADR-009 |
| R6 | Incydent RODO | Wysoki | Niskie | minimalizacja, polityka, procedura zgłaszania |
| R7 | Utrzymanie w pojedynkę po zaliczeniu | Średni | Wysokie | mało ekip na start, strona statusu |
| R8 | Support zjada marżę (jeśli wycenić godzinę na ok. 25 zł, jedna godzina obsługi ekipy to jej cała miesięczna marża; założenie) | Średni | Średnie | samoobsługa, FAQ, jasny regulamin; pomiar godzin w pilotażu |

## 8. Plan finansowy krótkoterminowy

- **Burn rate (miesięcznie, 4 ekipy pilotażowe, Haiku, MVP):** ok. 85 zł + 0,6 zł ≈ **86 zł**.
- **Runway:** budżet własny / burn. **Brak danych o budżecie.** Przykład obliczeniowy (nie Twoja kwota): przy 500 zł budżetu to ok. 5,8 miesiąca, przy 1000 zł ok. 11,6 miesiąca.
- **Break-even** (cena 30 zł, opłata 1,45 zł; pełna tabela w [zalozenia-kosztow.md](zalozenia-kosztow.md) §4):

| Wariant | Marża z ekipy | Próg bez pogody (85 zł) | Próg z pogodą (201 zł) |
|---|---|---|---|
| Haiku, MVP | 28,41 zł | 3 | nie dotyczy |
| Sonnet, MVP | 25,67 zł | 4 | nie dotyczy |
| Haiku, faza B, 1 wyszukiwanie | 27,35 zł | 4 | 8 |
| Sonnet, faza B, 2 wyszukiwania | 22,31 zł | 4 | **10** |

  Z ekipami Free (każda z wyczerpanym limitem, Sonnet, faza B): 50 ekip Free podnosi próg bez pogody z 4 do 6, 200 do 9, 500 do 17. **Liczba ekip Free jest nieznana.**
- **Limit działalności nierejestrowanej 2026:** 10 813,50 zł na kwartał ≈ 120 płacących ekip przez cały kwartał (dane z serwisów poradnikowych, **do sprawdzenia**).
- **Uwaga:** break-even liczy tylko koszty zmienne i stałe w złotych i **pomija wartość czasu autorki** (200–250 h pracy) oraz czas supportu.

## 9. Checklista MVP-Ready

- [ ] Krytyczne integracje zaimplementowane i przetestowane
- [ ] Automatyczny onboarding i śledzenie kluczowych zdarzeń (`agent_runs`, zdarzenia ścieżki)
- [ ] Monitoring (uptime, błędy) i backupy
- [ ] Płatności i prosty billing (w trybie testowym)
- [ ] Dokumentacja operacyjna dla supportu (regulamin, FAQ, procedura RODO)

## 10. Deliverables

- Arkusz osobo-dni i budżetu: [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv) (wymagany przez szablon; dodany po przeglądzie).
- Założenia i skrypt kosztów: [zalozenia-kosztow.md](zalozenia-kosztow.md), `ekonomia.py`.
- Lista integracji z oceną krytyczności: §4. Macierz priorytetów: §5.
- **Plan 30 / 90 / 180 dni** (poprawiony; poprzednia wersja GTM obiecywała pilotaż w 90 dni, a ten plik mówił, że MVP się nie mieści):
  - **30 dni:** lista wymagań i termin od prowadzącego; 10 rozmów discovery (E1), concierge (E2), landing (E3); decyzja o wariancie zakresu (W0–W3); ADR-002, -003, -006; szkielet konta i ekipy.
  - **90 dni:** budowa po bramce (min. 5 rozmów). Przy 15 h tygodniowo W1 zajmuje ok. 72 dni, W2 ok. 87, W3 ok. 93 (117 z buforem); **przy 10 h tygodniowo żaden wariant nie mieści się w 90 dniach**. Pilotaż w aplikacji dopiero po MVP.
  - **180 dni:** pilotaż 4 ekip, pomiar z `agent_runs`, decyzja: Tier 2, pivot (model zdarzeniowy lub segment) albo zamknięcie.
  - Właściciel wszystkich zadań: autorka (jedyna osoba).

## [RISKS]

- **Czas jest największym zasobem i największym ryzykiem**, a nie pieniądze (koszty miesięczne są małe).
- Wszystkie kwoty stałe to założenia; koszty jednorazowe, koszty pracy i runway nieznane.
- Break-even nie uwzględnia czasu pracy ani supportu; support i RODO przy jednej osobie mogą zjeść marżę.
- Zależność od jednego dostawcy AI: ceny mogą się zmienić; użycie tokenów to założenia do pomiaru.
- Liczba ekip Free jest nieznana, a każda kosztuje.

## Następny krok

`gtm-strategy` (zrobione) i uzupełnienie brakujących danych: godziny tygodniowo, budżet, termin. **Kluczowe pytanie:** ile godzin tygodniowo realnie możesz poświęcić na projekt i jaki jest termin oddania?
