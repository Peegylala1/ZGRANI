# MVP Scope — ZGRANI

*Stan: 13.12.2026. Procedura: `mvp-scoping`. Godziny to **szacunek, niezmierzony**, w dwóch wariantach: praca bez asystenta AI oraz z asystentem AI (generowanie typowego kodu, interfejsu i testów). **Plan autorki: 5 tygodni budowy z pomocą AI.** Kod MVP powstaje dopiero po bramce z [opis-aplikacji.md](opis-aplikacji.md) (sekcja 9).*

## Target Metrics (co walidujemy)

- **Główna hipoteza:** ekipa przechodzi w ZGRANI od rolki do spotkania, które się odbywa.
- **Metryka sukcesu:** co najmniej 2 spotkania ustalone w ZGRANI na ekipę miesięcznie, z czego co najmniej 70% dochodzi do skutku.
- **Metryka przychodu (pomocnicza, po uruchomieniu MVP):** co najmniej 1 rezerwacja przez link partnera na ekipę w pierwszych 2 miesiącach. To inny, wyższy próg niż w bramce przed budową (tam: co najmniej 1 rezerwacja łącznie w concierge).

## Core Loop

Organizator zakłada ekipę → wysyła link → ekipa dodaje rolki (link + notatka) → głosuje lub prosi Łowcę o 3 propozycje → zaznacza dostępność → aplikacja wybiera termin → każdy może dodać spotkanie do swojego kalendarza (plik .ics) → (przy wyjściu) link do biletów partnera → po spotkaniu ekipa wraca z kolejną rolką.

## Audyt funkcji: cztery pytania

| Funkcja | Bez niej nie ma wartości? | Ktoś zapłaci/wróci dzięki niej? | Da się ręcznie? | < 4 h? | Decyzja |
|---|---|---|---|---|---|
| Tablica pomysłów z rolek | tak | tak (powód powrotu) | nie | nie | **Tier 1** |
| Głosowanie | tak | — | tak (czat) | nie | **Tier 1** |
| Termin z wyborem najlepszego | tak | — | tak (ankieta) | nie | **Tier 1** |
| Eksport do kalendarza (.ics) | nie | wspiera powrót | — | tak | **Tier 1** |
| Dołączanie z linku bez konta | tak (bez tego ekipa nie dołączy) | — | nie | nie | **Tier 1** |
| Lista osób i prosty podział zadań | częściowo | — | tak | nie | **Tier 1** (zadania można przesunąć) |
| Link partnera z oznaczeniem „Partner” | nie dla użytkownika, tak dla przychodu | tak (prowizja) | tak | nie | **Tier 1** |
| Łowca pomysłów (agent AI) | nie | możliwe | tak (concierge) | nie | **Tier 1**, wymóg projektu |
| Przypomnienia e-mail | nie | wspiera powrót | tak | nie | Tier 2 |
| Pełna synchronizacja kalendarza | nie | — | — | nie | Tier 3 |
| Zakup biletów w aplikacji | nie | tak | link wystarcza | nie | Tier 3 |
| Plan B (pogoda) | nie | — | tak | nie | Tier 3 |

## Tier 1 (Must-Have) z estymatą

| Obszar | Element | h bez AI | h z pomocą AI |
|---|---|---|---|
| Rdzeń | tablica pomysłów: link, notatka, kategoria dom/wyjście, podgląd linku | 16 | 10 |
| Rdzeń | głosowanie | 10 | 5 |
| Rdzeń | dostępność i wybór najlepszego terminu (algorytm w kodzie, nie w AI) | 18 | 10 |
| Rdzeń | eksport spotkania do kalendarza (.ics) | 4 | 2 |
| Rdzeń | dołączanie z linku bez konta | 10 | 6 |
| Rdzeń | lista osób i podział zadań | 10 | 5 |
| Rdzeń | link partnera z oznaczeniem i zliczaniem kliknięć | 6 | 3 |
| AI | Łowca pomysłów: pętla narzędzi (rolki ekipy + ręczny katalog wydarzeń i ofert w Szczecinie), limity, zgoda ekipy | 24 | 16 |
| Podstawa | konto organizatora (logowanie linkiem e-mail) | 12 | 4 |
| Podstawa | interfejs (mobile-first) | 30 | 15 |
| Podstawa | testy jednostkowe i E2E | 14 | 7 |
| Podstawa | bezpieczeństwo i prywatność (RODO, polityka, usuwanie danych) | 14 | 8 |
| Podstawa | wdrożenie | 8 | 3 |
| Podstawa | e-maile systemowe | 4 | 1 |
| | **Razem** | **180** | **95** |

**Harmonogram budowy (plan autorki): 5 tygodni**, czyli 95 h / 5 ≈ **19 h tygodniowo** (4 tygodnie: ok. 24 h tygodniowo). Z buforem 20% (dolna granica z `resource-analysis`): 114 h, ok. 23 h tygodniowo przez 5 tygodni.

**Jeśli tygodniowo wyjdzie mniej czasu**, w tej kolejności wypadają: podział zadań (zostaje sama lista osób), e-maile systemowe, podgląd rolek (zostaje link i notatka), część interfejsu; agent Łowca zostaje w wersji z jednym narzędziem (zapisane rolki ekipy). Takie cięcia dają ok. 75–80 h, czyli 5 tygodni przy ok. 15 h tygodniowo.

Liczby dla porównania: inne plany w repozytorium prowadzącego szacowały MVP na 40–50 h (BookClub Pro), 10–12 dni (Śmieciarka) lub 2–3 tygodnie (SkillReclaim); żadna z tych wartości nie jest zmierzona, a projekty nie miały agenta AI.

**Limit procedury ≤ 200 h:** spełniony w obu wariantach (180 h bez AI, 95 h z AI). Wariant bez AI z buforem 25% (225 h) przekracza limit; wariant z AI z buforem mieści się z zapasem.

**Przyjęta definicja rdzenia:** funkcje pętli „rolka → decyzja → termin → (bilety)” **razem z agentem Łowcą**, bo to on pomaga w decyzji; bez interfejsu i podstawy technicznej. Przy tej definicji wariant z AI ma **60%** (57 z 95 h), czyli spełnia próg, a wariant bez AI 54% (98 ze 180 h), czyli nie spełnia. Pozostałe liczenia dla przejrzystości:

**Udział rdzenia według innych definicji (wariant bez AI):** same funkcje rdzenia 74 h (41%); z agentem 98 h (54%); z interfejsem, który obsługuje rdzeń, 128 h (71%). W wariancie z AI: rdzeń 41 h (43%), z agentem 57 h (60%), z interfejsem 72 h (76%).

## Tier 2 (pierwsza aktualizacja)

Przypomnienia e-mail dla osób, które nie zaznaczyły dostępności; historia spotkań ekipy; ulubione pomysły.

## What's Intentionally Cut

Zakup biletów w aplikacji i płatności, stałe umowy z lokalnymi partnerami, dwustronna synchronizacja kalendarzy, Plan B i prognoza pogody, wyszukiwanie wydarzeń w internecie przez AI, wersje dla rodzin i par, aplikacja natywna. Pobieranie treści rolek: **nigdy** (do modelu trafia link i notatka ekipy).

## Tech Stack

Next.js + TypeScript, Supabase (PostgreSQL i logowanie), Vercel, API Claude (Haiku 5.5), szczegóły: [tech-stack-audit.md](tech-stack-audit.md).

## Red Lines (czego nie wolno ciąć)

- Logowanie i bezpieczeństwo danych ekip.
- **Działająca płatność:** szablon wymaga jej w MVP. Odstępstwo: ZGRANI nie pobiera płatności od użytkowników, a przychód idzie przez link partnera. Do potwierdzenia z prowadzącym.
- Wysyłka wartości do użytkownika: termin w kalendarzu (.ics) to „Data Output” tego MVP.
- Hosting do ok. $20 miesięcznie: w pilotażu plany darmowe (do sprawdzenia warunki użycia komercyjnego).

## Checklist gotowości

- [ ] Bramka przed budową spełniona (concierge + partner + co najmniej 1 zmierzona rezerwacja)
- [x] Core loop opisany w jednym zdaniu
- [x] Tier 1 ≤ 200 h (oba warianty)
- [x] Harmonogram: 5 tygodni z pomocą AI
- [ ] Potwierdzone ok. 19–20 h tygodniowo albo wybrane cięcia z listy powyżej
- [ ] Polityka prywatności i zgoda na AI

## Monitorowanie po starcie

Spotkania ustalone na ekipę tygodniowo, odsetek spotkań, które się odbyły, rolki dodane na ekipę, odsetek ekip wracających po 7 dniach, kliknięcia w linki partnerów i rezerwacje.

## [RISKS]

- Wariant „z pomocą AI” zakłada, że kod generowany przez AI działa po niewielkich poprawkach; błędy w takim kodzie mogą zjeść oszczędność czasu.
- 5 tygodni wymaga ok. 19–20 h tygodniowo; przy innych zajęciach to dużo.
- Podgląd rolek zależy od zasad TikToka i Instagrama.
- Agent AI zwiększa koszt i złożoność, a jego wartość nie jest jeszcze sprawdzona.
- Bez bufora harmonogram jest napięty.

## Następny krok

[user-journey-map.md](user-journey-map.md) i [tech-stack-audit.md](tech-stack-audit.md).

**Kluczowe pytanie:** czy concierge pokaże, że bez agenta AI ekipy też się decydują, czyli czy agent jest wartością, czy tylko wymogiem?
