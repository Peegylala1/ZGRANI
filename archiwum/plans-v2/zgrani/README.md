# ZGRANI — plan projektu SaaS

**Autorka:** Laura Glina
**Przedmiot:** Tworzenie aplikacji internetowych 2026/2027
**Stan dokumentów:** 30.11.2026 (wersja 2, po przeglądzie niezależnego agenta; wersja 1: 29.11.2026)
**Status:** 🟡 w trakcie walidacji. Werdykt procedury `kill-the-idea`: **PIVOT modelu biznesowego** (produkt zostaje, hipoteza płatnej subskrypcji wymaga zmiany), patrz [kill-the-idea.md](kill-the-idea.md).

> **Uczciwość danych.** Dokumenty powstały z pomocą asystenta AI i są wersją roboczą do weryfikacji przez autorkę. Zasada z `SKILL.md`: żadnych zmyślonych danych rynkowych. Liczby mają źródło (adres w pliku), pochodzą ze skryptu `ekonomia.py` albo są oznaczone jako **hipoteza**, **założenie** lub **brak danych**; mogą jednak zawierać błędy, dlatego wersja 2 poprawia kilkanaście z nich (lista w „Historii zmian"). Ceny i funkcje konkurentów pochodzą z opisów w sklepach i serwisach, **bez testów w aplikacjach**, i są do weryfikacji. Rozmów z przyszłymi użytkownikami (discovery) dotąd **nie przeprowadzono**, więc oceny Confidence są niskie z założenia.

## Opis

ZGRANI to aplikacja webowa, w której ekipa znajomych w jednym miejscu ustala, **co robi, kiedy i kto przyjdzie**, zamiast gubić się w wiadomościach na czacie. Ekipa tworzy aktywność z kilkoma możliwymi terminami, każdy zaznacza, kiedy może, a aplikacja liczy najlepszy termin. Wbudowany **Copilot AI** podpowiada pomysły na aktywności i pilnuje, żeby nikt nie zapomniał odpowiedzieć. Użytkownicy nie potrzebują własnych kont w narzędziach AI, a koszt AI ponosi aplikacja.

Model, który testujemy: darmowy rdzeń plus płatny plan **Plus za 30 zł miesięcznie za całą ekipę**. Analiza pokazuje, że ta cena jest hipotezą bez poparcia w danych (patrz [monetization-strategy.md](monetization-strategy.md)).

## Spis treści

Zalecana kolejność czytania: od opisu do ryzyk.

| Plik | Procedura | Co zawiera | Status |
|---|---|---|---|
| [opis-projektu.md](opis-projektu.md) | opis źródłowy | cel, użytkownicy, MVP, agenci AI, architektura | gotowy |
| [idea-generation.md](idea-generation.md) | `idea-generation` | geneza pomysłu, test Solo-Dev, 4 warianty tej samej niszy | gotowy, ankieta niepełna |
| [ice-ranking.md](ice-ranking.md) | `ice-ranking` | ocena ICE czterech wariantów (JSON) | do przeliczenia po rozmowach |
| [kill-the-idea.md](kill-the-idea.md) | `kill-the-idea` | pre-mortem, 5 filtrów, werdykt PIVOT | gotowy |
| [competitor-audit.md](competitor-audit.md) | `competitor-audit` | 7 konkurentów, macierz, luki | desk research, bez testów ręcznych |
| [icp-persona.md](icp-persona.md) | `icp-persona` | karta ICP, macierz problemów, skrypt rozmowy | hipotezy, 0 z 10 rozmów |
| [job-to-be-done.md](job-to-be-done.md) | `job-to-be-done` | Core JTBD, hipotetyczne snapshoty | hipotezy, 0 z 10 rozmów |
| [mvp-scoping.md](mvp-scoping.md) | `mvp-scoping` | Tier 1/2/3, estymaty godzin, red lines | gotowy, estymaty niezmierzone |
| [user-journey-map.md](user-journey-map.md) | `user-journey-map` | ścieżka 7 etapów, wąskie gardło | hipotezy |
| [monetization-strategy.md](monetization-strategy.md) | `monetization-strategy` | jednostka wartości, tiery, konwersja | gotowy, cena do testu |
| [tech-stack-audit.md](tech-stack-audit.md) | `tech-stack-audit` | stack, ocena 4 osi, ADR-003 | gotowy, decyzja otwarta |
| [resource-analysis.md](resource-analysis.md) | `resource-analysis` | czas, budżet, próg opłacalności | brak: koszty jednorazowe i runway |
| [gtm-strategy.md](gtm-strategy.md) | `gtm-strategy` | kanały, plan startu, 5 eksperymentów, kalendarz treści | hipotezy |
| [zalozenia-kosztow.md](zalozenia-kosztow.md) | załącznik | założenia i wyniki rachunku kosztów AI, marży i progu opłacalności | założenia do podmiany na pomiar |
| [ekonomia.py](ekonomia.py) | załącznik | skrypt, który odtwarza liczby z załącznika | uruchomienie: `python3 ekonomia.py` |
| [osobo-dni-i-budzet.csv](osobo-dni-i-budzet.csv) | `resource-analysis` | arkusz osobo-dni i budżetu (wymagany przez szablon) | część pozycji: brak danych |

## Kluczowe wnioski

1. **Problem jest realny i dobrze obsłużony.** Terminy, wydarzenia i plany ekip znajomych obsługują już darmowe lub tanie narzędzia, także z AI (Doodle, Rallly, Howbout, Partiful, Cobble, TRIPTI.ai, NextMove). Brak konkurencji to nie jest argument tego projektu.
2. **Cena 30 zł miesięcznie za ekipę (300–360 zł rocznie) mieści się w zakresie płatnego miejsca w Rallly i Doodle (ok. 288–720 zł rocznie, zależnie od źródła), ale jest 2,5–3 razy wyższa niż roczny plan NextMove i 5–6 razy wyższa niż jednorazowy zakup w TRIPTI.ai.** Ceny z opisów w sklepach i serwisach, do weryfikacji. Werdykt to PIVOT modelu płatności; zastrzeżenie: zmiana abonamentu na pass nie rozwiązuje problemu dystrybucji, więc jako biznes pomysł jest bliżej ABANDON niż PROCEED (patrz [kill-the-idea.md](kill-the-idea.md)).
3. **Koszt AI nie jest barierą.** Dla ekipy Plus z wyczerpanymi limitami to w MVP 0,14 zł (Haiku 5.5) do 2,88 zł (Sonnet 5.5) miesięcznie, a z fazą B 1,20–6,24 zł. Marża z jednej ekipy to 22–28 zł, a próg opłacalności to 3–4 płacące ekipy (8–10 z komercyjną pogodą w fazie B), **bez wartości czasu autorki i bez kosztu ekip Free**. Pełne założenia i wyniki: [zalozenia-kosztow.md](zalozenia-kosztow.md).
4. **Największa niewiadoma to popyt i dystrybucja**, a nie technologia. Wszystkie oceny ICE wychodzą w przedziale Low, bo Confidence jest niskie. To stan sprzed rozmów, a nie wyrok.
5. **Prawdopodobne wąskie gardło:** wymóg zakładania konta przez każdego zaproszonego, podczas gdy część konkurentów pozwala głosować bez konta (patrz [user-journey-map.md](user-journey-map.md)).

## [RISKS] najważniejsze

- Brak dowodu na gotowość zapłaty i brak kanału dystrybucji poza znajomymi.
- Zakres MVP: pełny wariant to dokładnie 200 h (limit procedury) bez bufora i 250 h z buforem 25%; rdzeń to 39–55% czasu zależnie od definicji (procedura wymaga 60%+). Są cztery warianty zakresu (136 / 154 / 186 / 200 h); wybór zależy od tego, czy oddawana aplikacja musi mieć agenta AI ([mvp-scoping.md](mvp-scoping.md)).
- Wymagania prowadzącego (termin, forma oddania i obrony, punktacja) nadal nieznane.
- Prawo, podatki, RODO, forma działalności i operator płatności do sprawdzenia przed pierwszą złotówką (to nie jest porada prawna).

## Następny krok

Około **10 krótkich rozmów discovery** z osobami, które organizują spotkania w grupie (skrypt w [icp-persona.md](icp-persona.md)), oraz uzyskanie od prowadzącego listy wymagań i odpowiedzi na pytania z tabeli poniżej. Wyniki rozmów podmieniają hipotezy w tych dokumentach. Rekomendacja: min. 5 rozmów przed budową ponad szkielet konta i ekipy.

**Kluczowe pytanie:** kto — poza Twoimi znajomymi — założy pierwszą ekipę i dlaczego miałby za to zapłacić?

**Pytania do prowadzącego** (nie da się ich rozstrzygnąć w repozytorium): (1) termin, forma oddania i obrony, punktacja; (2) czy agenci AI muszą być w pierwszej wersji i ilu; (3) czy płatność w trybie testowym wystarczy, czy jest wymagana; (4) czy cztery warianty jednego pomysłu zastępują 8–10 koncepcji z `idea-generation`; (5) czy hipotetyczne snapshoty są dopuszczalne, czy rozmowy są obowiązkowe; (6) czy progi pilotażu są akceptowane.

## Historia zmian

- **Wersja 2 (30.11.2026), po przeglądzie niezależnego agenta.** Poprawiono: liczby wariantów MVP (poprzednie „rdzeń + Strażnik ≈ 110 h" i „AI dokłada 40–50%" były błędne), dodano e-mail transakcyjny do MVP, rozdzielono koszt AI MVP i fazy B, uwzględniono ekipy Free w progu opłacalności, dodano załącznik z założeniami, skrypt i arkusz CSV, ujednolicono porównanie cen (ta sama jednostka, usunięto „najdroższy" i „już zarabiają"), poprawiono werdykt PIVOT o zastrzeżenie dystrybucji, naprawiono przykład progu ICE (6×7×7 = 29,4 to nadal Low), usunięto obietnice funkcji spoza MVP z planu Plus, poprawiono sprzeczności harmonogramu, dodano brakujące sekcje szablonów (konkurencja: URL-e, MVP Scope, Metrics; monetyzacja: Go-Live Checklist; stack: CDN, WAF; GTM: kalendarz treści i warianty landing page), dodano cztery filtry z `AGENTS.md`.
- **Nadal otwarte (wymagają działań autorki lub prowadzącego):** rozmowy discovery, testy ręczne konkurentów, rynek polski, odpowiedzi ankiety `idea-generation`, termin i wymagania prowadzącego, ADR-003/006/009.
- **Wersja 1 (29.11.2026):** pierwsza wersja całego folderu.

## Repozytorium

Projekt realizowany w ramach: https://github.com/krzysztofsaja/architekt-biznesu-saas (metodyka: skill `saas-architect`).
