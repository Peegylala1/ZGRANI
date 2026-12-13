# Idea Generation — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Procedura: `idea-generation` (wariant ankiety dla niedoświadczonego twórcy).*

Pomysł ZGRANI pochodzi od autorki (nie powstał w tej procedurze). Ten dokument robi trzy rzeczy: zapisuje kontekst twórcy, sprawdza pomysł testem Solo-Dev i generuje **cztery warianty tej samej niszy**, żeby `ice-ranking` miał co porównywać.

## 1. Kontekst twórcy (ankieta dla niedoświadczonego twórcy)

| Pytanie | Odpowiedź | Źródło |
|---|---|---|
| Co już wiesz o kodowaniu? | Początkująca w tworzeniu aplikacji internetowych; uczy się z pomocą asystenta AI | deklaracja autorki |
| Narzędzia AI | Używa asystenta AI do nauki i pracy nad projektem | deklaracja autorki |
| Czas i zasoby | **Brak danych:** ile godzin tygodniowo i jaki budżet własny | do uzupełnienia |
| Co Cię interesuje? | Planowanie spotkań i aktywności ekipy znajomych; prototyp UX/IA (17 ekranów) wykonany samodzielnie | dokumentacja autorki |
| Dlaczego AI? | Wymóg kursu (aplikacja z agentami AI) i chęć zarobienia na produkcie | deklaracja autorki |
| Pomoc i nauka | Prowadzący kursu, asystent AI w roli nauczyciela | deklaracja autorki |
| Mały cel | Ekipa ustala termin w aplikacji w ciągu doby (próg pilotażu) | koncepcja projektu |

**Luka:** brak odpowiedzi o czasie i budżecie blokuje wiarygodną ocenę wykonalności w [resource-analysis.md](resource-analysis.md).

### Odstępstwo od szablonu `idea-generation` (dodane po przeglądzie)

Szablon zakłada 8–10 koncepcji, pełną ankietę, blok na pomysł użytkownika i „Mechanizm Selekcji". Tutaj pomysł (ZGRANI) pochodzi od autorki, więc zamiast 8–10 niezależnych koncepcji powstały **cztery warianty tej samej niszy** (sekcja 3). To odstępstwo, nie spełnienie szablonu: inne nisze nie były badane. **Pytanie do prowadzącego:** czy to wystarczy, czy ma powstać szersza lista koncepcji?

Ankieta jest uzupełniona tylko częściowo. Brakuje Twoich odpowiedzi na: (3) ile godzin tygodniowo i jaki budżet, (5) czy zarabiać od razu, czy budować portfolio, (4) jaki problem Cię irytuje poza planowaniem ekipy, (6) wolisz niskie ryzyko czy duży wpływ. Bez nich nie generuję dodatkowych koncepcji, żeby nie zgadywać.

## 2. Test Solo-Dev dla pomysłu ZGRANI (cztery kryteria)

| Kryterium | Wynik | Uzasadnienie |
|---|---|---|
| **Low Support** (bez wsparcia 24/7) | ✅ z zastrzeżeniem | Nie ma SLA ani obsługi w czasie rzeczywistym, ale sprawy RODO i płatności wymagają procedur (patrz [kill-the-idea.md](kill-the-idea.md), Support Trap) |
| **High Pain** (palący problem, nie estetyka) | ⚠️ niepewne | Chaos w czatach jest uciążliwy, ale nie „pali pieniędzy". Czy to krwawienie czy witamina, zmierzą rozmowy i pilotaż |
| **No Viral Dependency** (wartość bez efektu sieciowego) | ⚠️ częściowo | Organizator sam dostaje wartość od Łowcy (pomysły), ale termin ustalony wymaga odpowiedzi innych osób (patrz [user-journey-map.md](user-journey-map.md)) |
| **Monetization Clarity** (za co płacą) | ⚠️ niejasne | Płatnik (organizator) i beneficjenci (ekipa) to różne osoby, a darmowe alternatywy istnieją (patrz [competitor-audit.md](competitor-audit.md)) |

Procedura mówi wprost, że pomysł nie powinien konkurować z gigantami. ZGRANI dotyka funkcji, które mają komunikatory i kalendarze (ankiety, wydarzenia). To ryzyko jest rozpisane w filtrze „Feature, not a product".

## 3. Cztery warianty tej samej niszy

### Wariant A — ZGRANI pełny (stan obecny)
- **One-liner:** jedno miejsce, w którym ekipa ustala co, kiedy i kto, z Copilotem AI.
- **Why now:** koszt AI na ekipę to grosze (Haiku 5.5: $0,10 / $0,50 za milion tokenów wejścia / wyjścia, sprawdzone 28.11.2026; MVP: 0,14–2,88 zł, z fazą B 1,20–6,24 zł na ekipę miesięcznie, patrz [resource-analysis.md](resource-analysis.md)). **Ostrzeżenie:** ten sam trend ułatwia wejście konkurentom, a aplikacje AI do planowania w grupie już istnieją.
- **Target:** organizator ekipy znajomych (hipoteza).
- **Unfair advantage dla Solo-Deva:** brak udowodnionej. Kandydaci: język polski i polski kontekst, pamięć ekipy.
- **Monetization Idea:** Plus 30 zł miesięcznie za ekipę (hipoteza bez poparcia w danych).

### Wariant B — „Termin i deklaracje" (rdzeń bez AI jako produkt)
- **One-liner:** prosta, darmowa ankieta terminów z deklaracjami i kalendarzem ekipy, po polsku, z AI jako opcjonalnym dodatkiem.
- **Why now:** popyt jest udowodniony przez istnienie płatnych i darmowych narzędzi (Doodle, Rallly, When2meet).
- **Target:** jak w A.
- **Unfair advantage:** polski interfejs i prostota. Słaba, bo rynek jest zatłoczony.
- **Monetization Idea:** freemium z limitem historii, płatny dodatek za AI.

### Wariant C — „Łowca pomysłów" jako micro-SaaS (single-feature)
- **One-liner:** narzędzie, które zamienia „nie wiemy, co robić" w 3 konkretne propozycje dopasowane do okolicy, budżetu i liczby osób.
- **Why now:** jak w A. Framework: Micro-SaaS (jedna funkcja robiona dobrze).
- **Target:** każdy, kto organizuje wyjście (szerszy niż ekipa).
- **Unfair advantage:** katalog polskich aktywności domowych i lokalnych (do zbudowania).
- **Monetization Idea:** płatność jednorazowa lub za zdarzenie (do testu).

### Wariant D — B2B: planer wydarzeń integracyjnych
- **One-liner:** to samo, ale dla organizatorów wydarzeń integracyjnych w kołach naukowych, klubach i małych firmach.
- **Why now:** brak danych.
- **Target:** organizatorzy płaceni lub działający w organizacjach (hipoteza całkowicie niezweryfikowana).
- **Unfair advantage:** brak.
- **Monetization Idea:** abonament organizacji. **Brak danych** o rynku i budżetach.

## 4. Selekcja

Warianty A–D są oceniane w [ice-ranking.md](ice-ranking.md). Pre-mortem dla wariantu A jest w [kill-the-idea.md](kill-the-idea.md).

## [RISKS]

- Pomysł nie został zweryfikowany z użytkownikami; „Why now" opiera się na trendzie cen AI, który działa też na korzyść konkurencji.
- Warianty B–D są szkicami bez badań. Wariant D to najbardziej spekulacyjny.
- Brak danych o czasie i budżecie autorki.

## Następny krok

`ice-ranking` (zrobiony), potem `kill-the-idea` (zrobiony), potem rozmowy discovery. **Kluczowe pytanie:** który z wariantów A–C chcesz, żeby rozmowy discovery sprawdziły w pierwszej kolejności?
