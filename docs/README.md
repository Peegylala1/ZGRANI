# ZGRANI — dokumentacja projektowa

**Autorka:** Laura Glina · **Kierunek:** Kognitywistyka komunikacji, studia II stopnia, 1 rok · **Przedmiot:** Tworzenie aplikacji internetowych 2026/2027 · **Stan:** 13.12.2026

**ZGRANI** pomaga ekipie znajomych przejść od rolki z TikToka lub Instagrama, wysłanej do czatu, do spotkania, które naprawdę się odbywa: w domu (DIY, przepisy, planszówki) albo na mieście (kino, jarmark, wypad w okolicę). Ekipa zapisuje pomysły, głosuje, ustala termin i listę osób, a przy wyjściach kupuje bilety u partnerów. Agent AI (Łowca pomysłów) proponuje opcje, gdy ekipa nie może się zdecydować. Aplikacja jest darmowa dla użytkowników i zarabia na prowizjach od partnerów.

Dokumentacja powstała według procedur skilla `saas-architect` z repozytorium prowadzącego. Przygotowano ją z pomocą asystenta AI, a stres-test `kill-the-idea` wykonał niezależnie agent w VS Code.

**Status projektu:** walidacja przed budową. Nie przeprowadzono jeszcze rozmów z użytkownikami, więc persona, JTBD i liczby to **hipotezy** do sprawdzenia; tam, gdzie brakuje danych, dokumenty piszą „brak danych”.

## Spis dokumentów

| Faza | Dokument | Procedura | Status |
|---|---|---|---|
| — | [opis-aplikacji.md](opis-aplikacji.md) | opis dla prowadzącego (wersja 5.1) | propozycja do akceptacji |
| Discovery | [kill-the-idea.md](kill-the-idea.md) | `kill-the-idea` | werdykt: PIVOT z warunkami |
| Discovery | [ice-ranking.md](ice-ranking.md) | `ice-ranking` | 3 warianty, wszystkie Low |
| Market Fit | [competitor-audit.md](competitor-audit.md) | `competitor-audit` | nieukończony: wstępny desk research, bez testów ręcznych |
| Market Fit | [icp-persona.md](icp-persona.md) | `icp-persona` | nieukończony: hipoteza, 0 z 10 rozmów |
| Market Fit | [job-to-be-done.md](job-to-be-done.md) | `job-to-be-done` | nieukończony: 3 hipotetyczne snapshoty, 0 prawdziwych |
| Product Scope | [mvp-scoping.md](mvp-scoping.md) | `mvp-scoping` | 5 tygodni, ok. 95 h z pomocą AI (180 h bez) |
| Product Scope | [user-journey-map.md](user-journey-map.md) | `user-journey-map` | cele, bez pomiarów |
| Product Scope | [monetization-strategy.md](monetization-strategy.md) | `monetization-strategy` | prowizje: stawki nieznane |
| Feasibility | [tech-stack-audit.md](tech-stack-audit.md) | `tech-stack-audit` | stack Starter |
| Feasibility | [resource-analysis.md](resource-analysis.md) + [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv) | `resource-analysis` | godziny tygodniowo: założenie |
| Feasibility | [gtm-strategy.md](gtm-strategy.md) | `gtm-strategy` | 6 eksperymentów na 90 dni |

**Pominięta procedura:** `idea-generation`. Pomysł ZGRANI pochodzi od autorki, więc zamiast generowania 8–10 koncepcji porównano trzy warianty jego zakresu w [ice-ranking.md](ice-ranking.md).

## Najważniejsze wnioski

1. **Problem jest realny, ale nie potwierdzony:** pomysły z rolek giną w czacie, a spotkania się odkładają. Sprawdzą to rozmowy i miesiąc testu ręcznego (concierge) z 3 ekipami.
2. **Dwa rodzaje spotkań, jeden rezultat:** spotkania w domu budują częste użycie i są darmowe, wyjścia dają przychód z prowizji. Związek między nimi to główna hipoteza biznesowa.
3. **Bramka przed budową:** kod MVP powstaje dopiero, gdy co najmniej 2 z 3 ekip wracają do narzędzia, jest partner z konkretną prowizją i przez jego link lub kod przeszła co najmniej 1 zmierzona rezerwacja ([opis-aplikacji.md](opis-aplikacji.md), sekcja 9).
4. **MVP:** budowa w 5 tygodni (ok. 95 h z pomocą AI, ok. 19–20 h tygodniowo), jeden agent AI, bez płatności od użytkowników.

## Historia wersji

- **v1–v2 (28–30.11.2026):** ekipy znajomych, abonament 30 zł za ekipę. Werdykt PIVOT; materiały w folderze `archiwum/` repozytorium.
- **v3 (02.12):** organizator wyjazdów z zaliczkami. Odrzucona, bo zmieniała istotę pomysłu.
- **v4 (03.12):** rolki → spotkanie, dom + wyjścia, prowizje. Stres-test: PIVOT.
- **v5–5.1 (05–13.12):** jeden rezultat, zawężony pilotaż, mniejsze MVP, bramka przed budową. Stres-test: PIVOT z warunkami. Ta wersja jest podstawą dokumentacji.

## [RISKS]

Zmiana nawyku ekip (czat zamiast aplikacji), niepotwierdzona ekonomika prowizji, łatwość skopiowania funkcji, zależność od zasad TikToka i Instagrama. Szczegóły w [kill-the-idea.md](kill-the-idea.md).

## Następny krok

10 rozmów i concierge z 3 ekipami ([gtm-strategy.md](gtm-strategy.md), eksperymenty E1–E3).

**Kluczowe pytanie:** czy ekipy, które dziś wysyłają sobie rolki do czatu, zaczną je zapisywać w ZGRANI, jeśli dzięki temu spotkania będą się częściej odbywać?
