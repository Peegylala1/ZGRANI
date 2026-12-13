# Kill The Idea (Pre-Mortem) — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Analizowany wariant: A (ZGRANI pełny, płatny plan Plus 30 zł miesięcznie za ekipę). Podstawa: przegląd opisów konkurencji w sklepach i serwisach (bez testów ręcznych) oraz własne założenia. Rozmów z użytkownikami nie było.*

## 1. Postawa

Zakładam, że ten projekt upadnie w ciągu 6 miesięcy, i szukam na to dowodów. Pytanie, które wraca przy każdym filtrze: **jak zdobędziesz pierwszą płacącą ekipę bez budżetu marketingowego?**

## 2. Pięć zabójczych filtrów

### Filtr 1: Distribution Hell — 🚩 krytyczny
Płatnikiem jest jeden organizator, a wartość powstaje dopiero, gdy odpowiedzą inni. Znajomi z pilotażu to nie jest kanał, to jednorazowy zastrzyk. Narzędzia z darmowym rdzeniem: Partiful (core darmowy; dane o zasięgu: **brak**), Howbout (plan darmowy z kalendarzem i dostępnością; według własnych materiałów producenta 7–10 mln pobrań, liczby się różnią). Koszt pozyskania ekipy: **brak danych**. Mechanizmy wzrostu („Wklej do czatu", podsumowanie ekipy do udostępnienia) to hipotezy. Przychód z ekipy to najwyżej 30 zł miesięcznie, a ekipy mogą odejść po jednym wydarzeniu (retencji nie znamy, więc LTV jest nieznane); przy takich założeniach płatny kanał się nie spina, a organiczny nie jest udowodniony.

### Filtr 2: Feature, Not a Product — 🚩 krytyczny
Wybór terminu to funkcja komunikatorów, kalendarzy i darmowych narzędzi (When2meet, Doodle, Rallly). Pomysły na aktywności z AI oferują już osobne aplikacje (Cobble, Planloop, NextMove, Continua), a według serwisu Sacra Apple Invites i WhatsApp Events mogą utowarowić podstawowe planowanie wydarzeń. Kombinacja „co + kiedy + kto + pamięć ekipy" jest pomysłem na produkt, ale nikt nie sprawdził, czy ktoś jej potrzebuje bardziej niż osobnych narzędzi.

### Filtr 3: The Support Trap — ⚠️ ostrzeżenie
Skomplikowanych integracji brak, ale: marża z jednej ekipy to ok. 27 zł miesięcznie, więc **godzina obsługi jednej ekipy może zjeść całą miesięczną marżę**. Do tego RODO (dane osób z ekip, możliwi nastolatkowie), zwroty, zapomniane hasła. Autorka obsługuje to w pojedynkę po zaliczeniu.

### Filtr 4: The „Nice-to-Have" Vitamin — ⚠️/🚩
Chaos w czatach jest uciążliwy, a nie bolesny finansowo. Hipoteza (bez źródła, do sprawdzenia w rozmowach): ekipy porzucają planowanie, gdy plan się rozmywa, a nie dlatego, że narzędzie jest złe. Dowodem na „krwawienie" byłby fakt, że ludzie już teraz płacą za coś podobnego. Tego nie mamy, a rynek mówi odwrotnie: ceny punktów odniesienia są niskie lub zerowe (patrz [competitor-audit.md](competitor-audit.md)). Palącość do zmierzenia w rozmowach i w pilotażu.

### Filtr 5: Zero-Moat — 🚩 krytyczny
Copilot to prompt plus API. Deweloper albo inna aplikacja skopiują go w weekend, a przy koszcie AI rzędu złotówek na ekipę nie ma tu bariery kosztowej dla nikogo. Potencjalna przewaga to **pamięć ekipy** (historia aktywności, rytuały, preferencje) oraz **polski kontekst**. Obie rzeczy trzeba dopiero zbudować i sprawdzić, czy mają znaczenie dla użytkowników.

## 2a. Cztery filtry metodyki z `AGENTS.md`

`AGENTS.md` każe filtrować każdy aspekt projektu przez cztery kryteria. Jawna ocena (dodana po przeglądzie):

| Filtr | Ocena | Uzasadnienie |
|---|---|---|
| Pain Point Severity (palący problem czy nice-to-have?) | 🚩 niepotwierdzony | uciążliwość tak, strata finansowa nie; palącość do zmierzenia w rozmowach |
| Time-to-Value | ⚠️ | Aha A1 (Łowca) w ≤ 5 min; Aha A2 (termin ustalony) zależy od innych osób i może trwać do 24 h |
| Scalability for Solo | ⚠️ | kod i koszt AI skalują się dobrze; support, RODO i nastolatkowie nie |
| Monetization Potential | 🚩 niepotwierdzony | jasna ścieżka (Plus), ale cena powyżej narzędzi AI i brak dowodu gotowości zapłaty |

## 3. Struktura raportu audytowego

### 🚩 RED FLAGS (krytyczne)
1. **Brak dowodu na gotowość zapłaty** przy darmowych i tanich alternatywach. Porównanie w tej samej jednostce (rok, kurs 4,0 zł za $, ceny z opisów i serwisów, do weryfikacji): ZGRANI 300–360 zł za **ekipę**; Rallly Pro ok. 288–336 zł za **miejsce** (źródła podają $6 miesięcznie i $84 rocznie, które się nie składają); Doodle ok. 336 zł za miejsce przy $7 miesięcznie albo ok. 720 zł przy $15; NextMove Pro ok. 120 zł; TRIPTI.ai Circle Boost ok. 60 zł jednorazowo. Wniosek: ZGRANI jest w zakresie cen płatnego miejsca w narzędziach do wyboru terminu (nie jest od nich wyraźnie droższy) i **2,5–3 razy droższy od NextMove oraz 5–6 razy od TRIPTI.ai**, czyli aplikacji AI do planowania w grupie, które publikują ceny.
2. **Brak kanału dystrybucji** poza kręgiem znajomych i brak danych o koszcie pozyskania.
3. **Brak bariery wejścia:** każdy element oferty ma darmowy odpowiednik gdzie indziej.
4. **Wymóg konta dla każdego zaproszonego** podczas gdy część konkurentów pozwala głosować bez konta (When2meet, Cobble, TRIPTI.ai). Link dla gościa bez konta jest dziś w fazie C, czyli po pilotażu.

### ⚠️ YELLOW FLAGS (ostrzegawcze)
1. Zakres MVP: pełny wariant to 200 h (limit procedury) bez bufora i 250 h z buforem; rdzeń to 39–55% czasu zależnie od definicji (procedura wymaga 60%+). Patrz warianty W0–W3 w [mvp-scoping.md](mvp-scoping.md).
2. Płatnik inny niż użytkownik (jedna osoba płaci za sześć).
3. Prywatność: nastolatkowie w ekipach, dane osób trzecich, pole tekstowe w Copilocie.
4. Licencje dostawców (pogoda komercyjna, TikTok/Instagram) i forma działalności do sprawdzenia przed przychodem.
5. Jedna osoba utrzymuje usługę po zaliczeniu.

### 💀 The „Death Scenario" (po 6 miesiącach)
MVP zajęło 3–6 miesięcy pracy (przy 10–15 h tygodniowo, patrz [resource-analysis.md](resource-analysis.md)), po czym nastał dwutygodniowy pilotaż. Aplikacja działa i jest zaliczona. Cztery ekipy znajomych używały jej z uprzejmości w pilotażu i z czasem wróciły do czatu. Poza kręgiem znajomych nikt nie zakłada ekip: zaproszeni muszą się rejestrować, a Partiful, Howbout i Cobble robią podobne rzeczy za darmo. Landing page przyciąga garstkę zapisów, żadna ekipa nie płaci 30 zł. Hosting kosztuje ok. 85 zł miesięcznie (założenie), przychodów nie ma, a autorka traci motywację do utrzymania. Projekt zostaje portfolio, a nie produktem.

### 📉 Verdict: **PIVOT**

Potencjał jest (problem realny, koszt AI znikomy, marża z ekipy wysoka), ale fundament biznesowy trzeba zmienić. Etykieta PIVOT dotyczy tu **modelu płatności**. **Zastrzeżenie z przeglądu (30.11.2026):** alternatywa z §4 zmienia tylko sposób płacenia. Cztery z pięciu filtrów (dystrybucja, feature a nie produkt, nice-to-have, zero-moat) zostają bez zmian po zamianie abonamentu na pass, więc **jako biznes pomysł jest bliżej ABANDON niż PROCEED WITH CAUTION**; pełny pivot musiałby objąć też segment lub kanał dystrybucji (patrz §4, wariant segmentowy). Jako projekt zaliczeniowy i pilotaż ZGRANI zachowuje wartość bez względu na to, czy się opłaci.

Oparcie werdyktu: desk research konkurencji i brak jakichkolwiek danych własnych. Werdykt zmieni się, gdy dane się pojawią.

## 4. Procedura wyjścia: bezpieczniejsza alternatywa

**Zostaw produkt, zmień model płatności.** Rdzeń (termin, deklaracje, kalendarz) zostaje **darmowy w całości (do 12 osób w ekipie, tak jak w obecnym planie Free)**, a płatność przechodzi z abonamentu miesięcznego na **model zdarzeniowy lub sezonowy** (jednorazowy „pass" za wydarzenie albo za sezon). W ten sposób sprzedają dodatki zbliżone aplikacje (np. TRIPTI.ai: Event Boost za wydarzenie, Circle Boost jednorazowo za krąg znajomych); **ich przychodów nie znamy**, znamy tylko cenniki. Różnica względem obecnego Plusa jest mała: Free już dziś zawiera cały rdzeń, więc zmienia się głównie forma i kwota płatności. Dzięki temu:
- bariera wejścia dla organizatora jest niższa niż przy subskrypcji,
- koszt AI na ekipę jest znikomy, więc darmowy rdzeń nie ruinuje projektu,
- cenę da się przetestować w rozmowach i w pilotażu: trzy warianty (np. 0 zł rdzeń + pass za wydarzenie, pass za sezon, obecne 30 zł miesięcznie).

Konkretne kwoty pass-ów trzeba wyznaczyć w rozmowach, bo nie mamy do tego danych. Szkic w [monetization-strategy.md](monetization-strategy.md).

**Wariant segmentowy (hipoteza z przeglądu 30.11.2026, bez oceny ICE, do rozmów discovery):** grupy cykliczne, w których organizator ma realny obowiązek i koszt, np. amatorska drużyna wynajmująca boisko, klub planszówkowy, koło naukowe. Tam ból jest bardziej palący niż przy jednorazowych wyjściach znajomych. To zmienia segment i kanał (organizacje zamiast przypadkowych ekip), czego sam pass nie robi. Wariant D z [ice-ranking.md](ice-ranking.md) (organizacje, B2B) jest podobny, ale droższy w sprzedaży.

**Zaliczenie a biznes.** Projekt można prowadzić jako zaliczeniowy bez tezy biznesowej: wartość edukacyjna nie zależy od tego, czy ktoś zapłaci. Warto to jasno rozdzielić w rozmowie z prowadzącym.

## 5. Warunki zmiany werdyktu na PROCEED WITH CAUTION

Po rozmowach discovery i pilotażu werdykt można podnieść, jeśli jednocześnie:
1. co najmniej 3 z 10 organizatorów spontanicznie wskazuje ból, który ZGRANI rozwiązuje, i mówi, ile zapłaci,
2. co najmniej 2 z 4 ekip pilotażowych deklaruje gotowość zapłaty (to sygnał, nie dowód) i nie rezygnuje po pilotażu,
3. pojawia się powtarzalny kanał pozyskania ekip poza znajomymi, choćby jeden z [gtm-strategy.md](gtm-strategy.md).

## [RISKS]

- Werdykt oparty na desk researchu: ceny i funkcje konkurentów pochodzą z opisów w sklepach i serwisach zewnętrznych, bez testów ręcznych.
- Rynek polski nie został zbadany (nie sprawdzono aplikacji polskich ani obsługi języka polskiego u konkurentów). Lokalna nisza jest hipotezą.
- Ryzyko odwrotne: zbyt surowa ocena zniechęci do projektu, który jako produkt edukacyjny ma sens. Dlatego pivot, a nie ABANDON.

## Następny krok

`icp-persona` i `job-to-be-done`, a przede wszystkim rozmowy discovery. **Kluczowe pytanie:** kto — poza Twoimi znajomymi — założy pierwszą ekipę i dlaczego miałby za to zapłacić?
