# ZGRANI — dokumentacja projektowa

**Autorka:** Laura Glina · **Kierunek:** Kognitywistyka komunikacji, studia II stopnia, 1 rok · **Przedmiot:** Tworzenie aplikacji internetowych 2026/2027 · **Stan:** 14.12.2026

**ZGRANI** pomaga ekipie znajomych przejść od rolki do spotkania w domu lub na wyjściu: rolka trafia do kafelka z konkretnymi informacjami, ekipa głosuje, a termin wymaga zatwierdzenia. Rozpakowywacz jest częścią Łowcy; Zwiadowca raz w tygodniu (w MVP uruchamiany przyciskiem, 1 źródło) zbiera wydarzenia w Szczecinie, a autorka akceptuje wpisy przed publikacją. Aplikacja pozostaje darmowa dla użytkowników i zakłada prowizje od partnerów przy wyjściach.

Dokumentacja powstała według procedur skilla `saas-architect` z repozytorium prowadzącego. Przygotowano ją z pomocą asystenta AI, a stres-test `kill-the-idea` wykonał niezależnie agent w VS Code.

**Status projektu:** walidacja przed budową. Nie przeprowadzono jeszcze rozmów z użytkownikami, więc persona, JTBD i liczby to **hipotezy** do sprawdzenia; tam, gdzie brakuje danych, dokumenty piszą „brak danych”.

## Spis dokumentów

| Faza | Dokument | Procedura | Status |
|---|---|---|---|
| — | [opis-aplikacji.md](opis-aplikacji.md) | opis dla prowadzącego (wersja 6.1) | zakres i harmonogram ustalone |
| Discovery | [idea-generation.md](idea-generation.md) | `idea-generation` | 8 koncepcji, wybór ZGRANI v6 |
| Discovery | [kill-the-idea.md](kill-the-idea.md) | `kill-the-idea` | werdykt: PIVOT z warunkami |
| Discovery | [ice-ranking.md](ice-ranking.md) | `ice-ranking` | 3 warianty, wszystkie Low |
| Market Fit | [competitor-audit.md](competitor-audit.md) | `competitor-audit` | nieukończony: wstępny desk research, bez testów ręcznych |
| Market Fit | [icp-persona.md](icp-persona.md) | `icp-persona` | nieukończony: hipoteza, 0 z 10 rozmów |
| Market Fit | [job-to-be-done.md](job-to-be-done.md) | `job-to-be-done` | nieukończony: 3 hipotetyczne snapshoty, 0 prawdziwych |
| Product Scope | [mvp-scoping.md](mvp-scoping.md) | `mvp-scoping` | plan „9 tygodni”: 159 h z pomocą AI (274 h bez), ok. 18 h tygodniowo |
| Product Scope | [user-journey-map.md](user-journey-map.md) | `user-journey-map` | cele, bez pomiarów |
| Product Scope | [monetization-strategy.md](monetization-strategy.md) | `monetization-strategy` | prowizje: stawki nieznane |
| Feasibility | [tech-stack-audit.md](tech-stack-audit.md) | `tech-stack-audit` | stack Starter |
| Feasibility | [resource-analysis.md](resource-analysis.md) + [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv) | `resource-analysis` | godziny tygodniowo: założenie |
| Feasibility | [gtm-strategy.md](gtm-strategy.md) | `gtm-strategy` | 6 eksperymentów na 90 dni |

## Najważniejsze wnioski

1. **Problem jest realny, ale nie potwierdzony:** pomysły z rolek giną w czacie, a spotkania się odkładają. Sprawdzą to rozmowy i miesiąc testu ręcznego (concierge) z 3 ekipami.
2. **Dwa rodzaje spotkań, jeden rezultat:** spotkania w domu budują częste użycie i są darmowe, wyjścia dają przychód z prowizji. Związek między nimi to główna hipoteza biznesowa.
3. **Bramka przed budową:** kod MVP powstaje dopiero, gdy co najmniej 2 z 3 ekip wracają do narzędzia, jest partner z konkretną prowizją i przez jego link lub kod przeszła co najmniej 1 zmierzona rezerwacja ([opis-aplikacji.md](opis-aplikacji.md), sekcja 9).
4. **MVP:** plan „9 tygodni” (decyzja autorki): 159 h z pomocą AI, ok. 18 h tygodniowo, z buforem 190,8 h (w limicie 200 h procedury). Dwóch agentów: Łowca (z Rozpakowywaczem) i Zwiadowca w wersji lite (1 źródło, uruchamiany przyciskiem).
5. **Bezpieczeństwo publikacji:** Zwiadowca używa tylko publicznych źródeł i nie publikuje bez ręcznej akceptacji; niedozwolone lub niepotwierdzone metody dostępu są wykluczone.

## Historia wersji

- **v1–v2 (28–30.11.2026):** ekipy znajomych, abonament 30 zł za ekipę. Werdykt PIVOT; materiały w folderze `archiwum/` repozytorium.
- **v3 (02.12):** organizator wyjazdów z zaliczkami. Odrzucona, bo zmieniała istotę pomysłu.
- **v4 (03.12):** rolki → spotkanie, dom + wyjścia, prowizje. Stres-test: PIVOT.
- **v5–5.1 (05–13.12):** jeden rezultat, zawężony pilotaż, mniejsze MVP, bramka przed budową. Stres-test: PIVOT z warunkami; wersja archiwalna, zastąpiona przez v6.
- **v6 (14.12):** kafelki z konkretnymi polami i terminami, Rozpakowywacz w Łowcy, zatwierdzanie terminów, share flow na Androidzie/iOS oraz cotygodniowy Zwiadowca z akceptacją autorki. Pełny MVP przeszacowany na 178 h z AI.
- **v6.1 (14.12):** decyzja autorki: plan „9 tygodni” (159 h z AI); Zwiadowca w MVP w wersji lite (1 źródło, przycisk), automatyzacja i 2–3 źródła po MVP.

## [RISKS]

Zmiana nawyku ekip, niepotwierdzona ekonomika prowizji, wzrost złożoności do 159 h, jakość ekstrakcji danych, dozwolony dostęp do publicznych źródeł oraz ograniczenia share flow. Szczegóły w [kill-the-idea.md](kill-the-idea.md).

## Następny krok

Decyzja autorki o wariancie MVP, następnie 10 rozmów i concierge z 3 ekipami ([gtm-strategy.md](gtm-strategy.md), eksperymenty E1–E3); pełnego zakresu nie budować przed spełnieniem bramki.

**Kluczowe pytanie:** czy funkcje v6 (kafelek z konkretami, wstępny termin, Udostępnij) wystarczająco poprawią aktywację i powroty ekip w concierge?
