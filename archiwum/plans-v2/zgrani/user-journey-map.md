# User Journey Map — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Ścieżka jest projektem i zbiorem hipotez, **nie zmierzono żadnej metryki**. Cele liczbowe to progi z procedury lub z planu pilotażu, a nie wyniki.*

## Success Metric (przed mapowaniem)

> **Ekipa 4–6 osób ustala termin aktywności w aplikacji w ciągu 24 godzin od jej utworzenia, bez ani jednej wiadomości o terminie w czacie.**

Drugi, krótszy wynik dla organizatora: **od linku do gotowej propozycji w ok. 1 minutę** (scenariusz S2).

Red Flag z procedury: sukces nie może być „użytkownik spędzi godzinę na konfiguracji". Tu nie jest, ale pojawia się inny problem: **sukces zależy od innych ludzi**.

## Dwa momenty Aha

Procedura wymaga Aha w ciągu 5 minut. ZGRANI nie spełni tego dla całego sukcesu, bo termin ustalony potrzebuje odpowiedzi innych osób. Dlatego dzielimy:

| Aha | Kto | Kiedy | Co |
|---|---|---|---|
| **A1** | organizator, sam | ≤ 5 min | Łowca zwraca 3 propozycje, które organizator chce pokazać ekipie |
| **A2** | cała ekipa | ≤ 24 h | ranking pokazuje „Sobota — 5 z 6 osób" i termin da się zatwierdzić |

**Kluczowa konsekwencja:** po A1 organizator musi poczekać na innych. Jeśli A1 jest słabe, użytkownik odpada, zanim zobaczy A2. Wynika z tego, że wartość „solo" (Łowca) jest krytyczna dla utrzymania, a nie dodatkiem.

## Oś czasu do A1 i odchylenia od szablonu (dodane po przeglądzie)

Szablon wymaga, żeby cała ścieżka etapów 1→5 zajęła maks. 3–5 minut. Poprzednia wersja dawała etapowi 3 „3–8 min", co przeczyło celowi A1 ≤ 5 min. Oś czasu po poprawce (od wejścia na stronę): etap 1 do 0:30; etap 2 do ok. 2:30; etap 3 do ok. 4:00; etap 4 do 30 s; etap 5 (A1) **do 5:00**. To budżet czasu do zmierzenia, nie wynik.

| Szablon wymaga | ZGRANI w MVP | Stan |
|---|---|---|
| Potwierdzenie e-mailem (instant-link) | tak, w Tier 1 ([mvp-scoping.md](mvp-scoping.md), 6 h) | zgodne |
| E-mail powitalny w ciągu 5 minut po rejestracji | nie | **odchylenie**: faza B, razem z przypomnieniem po 24 h |
| E-mail po 24 h („Gotów na następny krok?") | nie; w MVP organizator sam wysyła tekst „Wklej do czatu" | **odchylenie**: faza B (12 h) |
| Aha (A1) zależy od Łowcy | Łowca jest w wariantach W2 i W3, **nie ma go w W0 i W1** | jeśli Łowca zostanie odłożony, A1 = wstępnie wypełniona przykładowa aktywność z rankingiem (Quick Win 2): słabsze Aha, do porównania w pilotażu |

## Mapa 7-punktowa (organizator)

### Stage 1: Landing (0–30 s)
- [ ] Nagłówek mówi, co robi produkt, np. „Zgraj ekipę: co robicie, kiedy i kto przyjdzie" (nie „rozwiązanie AI").
- [ ] Propozycja wartości bez przewijania.
- [ ] Jasny przycisk „Załóż ekipę" (nie „Dowiedz się więcej").

**Friction (hipoteza):** zbyt wiele funkcji na landingu, pokazywanie planów cenowych zanim ktoś cokolwiek zobaczył.
**Aha:** „to rozwiązuje moje ciągłe umawianie się".

### Stage 2: Rejestracja (1–3 min)
- [ ] E-mail i hasło, bez telefonu i dodatkowych pól.
- [ ] Zgoda na AI dla ekipy jako osobny, jasny krok (wymóg prywatności, nie tarcie do usunięcia).
- [ ] Szybki start bez pytań, które można zadać później.

**Friction:** wymóg potwierdzenia e-mailem przed wejściem; formularz z pytaniami o budżet i okolicę.
**Aha:** wejście od razu do ekranu ekipy (nie ekranu ustawień).

### Stage 3: Pierwsze dane (do 4. minuty od wejścia na stronę)
- [ ] Jasna instrukcja: „Dodaj aktywność albo kliknij »Co robimy?«".
- [ ] Wstępnie wypełniony przykład (np. „Wieczór filmowy") do zmiany.
- [ ] Walidacja na bieżąco.

**Friction:** pusty ekran ekipy bez zaproszonych osób; długi formularz aktywności.
**Aha:** system przyjmuje aktywność i pokazuje kalendarz.

### Stage 4: Przetwarzanie (do 30 s)
- [ ] Pasek postępu z tekstem („Szukam pomysłów dla ekipy...") i możliwością przerwania.
- [ ] Jeśli Łowca trwa dłużej niż 5 s: pokazanie pierwszych szkiców w miarę napływania (strumień).
- [ ] Fallback: „Dodaj aktywność ręcznie" przy błędzie lub limicie.

**Friction:** biały ekran, brak informacji o limicie Copilota.

### Stage 5: Pierwszy wynik — Aha A1 ⭐ (≤ 5 min)
- [ ] 3–5 kart „POMYSŁ OD AI · szkic" z uzasadnieniem w jednym zdaniu.
- [ ] Przycisk „Dodaj do aktywności", „Nie dziś", ocena „Przydatne / Nieprzydatne".
- [ ] „Wklej do czatu": gotowy tekst z linkiem do wysłania ekipie.

**Friction:** pomysły oderwane od okolicy i budżetu; brak źródła i ceny; limit 3 uruchomień na Free pokazany zbyt wcześnie.
**Aha:** „mogę to pokazać ekipie, bez przepisywania".

### Stage 6: Odpowiedzi ekipy i druga akcja (1–3 dni)
- [ ] Zaproszeni dostają jedno pytanie: „Kiedy możesz?" (patrz niżej: ścieżka uczestnika).
- [ ] Organizator widzi, kto odpowiedział, w aplikacji (w MVP: powiadomienie w aplikacji, e-mail później).
- [ ] Strażnik proponuje jedno przypomnienie dla milczących; organizator zatwierdza.
- [ ] **Aha A2:** ranking „Sobota — 5 z 6 osób".

**Friction:** brak follow-upu poza aplikacją; wymóg konta dla uczestników (patrz poniżej).

### Stage 7: Konwersja do płatnego (7–30 dni)
- [ ] Oferta Plusa pokazana po wyczerpaniu 3 uruchomień Copilota w miesiącu i na końcu 30-dniowej próby (bez karty).
- [ ] Wyraźnie: co ekipa traci po okresie próbnym (nic nie jest kasowane).
- [ ] Płaci osoba, która założyła ekipę lub kliknie „Odblokuj dla ekipy"; widoczne „Plus od: <imię>".

**Friction:** płatnik inny niż użytkownicy; cena wyższa niż darmowe alternatywy ([competitor-audit.md](competitor-audit.md)).

## Ścieżka uczestnika (zaproszonego)

1. Klika link od organizatora (w czacie).
2. **Widzi prośbę o założenie konta** — ⚠️ tu może odpaść najwięcej osób.
3. Rejestruje się i widzi aktywność z terminami.
4. Zaznacza „kiedy mogę" (jedno pytanie).
5. Widzi wynik i „Jesteś zapisany/a!".

Konkurenci (When2meet, Cobble, TRIPTI.ai) pozwalają głosować bez konta ([competitor-audit.md](competitor-audit.md)). W ZGRANI głosowanie gościa jest w fazie C, czyli po pilotażu.

## Summary Metrics (cele z procedury, bez pomiaru)

| Etap | Cel (z procedury) | Stan |
|---|---|---|
| Landing → rejestracja | > 5% | brak pomiaru |
| Rejestracja → pierwszy wynik (A1) | > 70% | brak pomiaru |
| Pierwszy wynik → powrót w dniu 1 | > 40% | brak pomiaru |
| Próba → płatny | > 5% | brak pomiaru; **dla ZGRANI nie mamy żadnego punktu odniesienia** |
| Odpowiedź uczestnika bez przypomnienia | ≥ 80% (próg pilotażu) | brak pomiaru |

**Biggest Friction Point (hipoteza, nr 1):** wymóg zakładania konta przez zaproszonych w kroku 2 ścieżki uczestnika.

**Quick Wins (każdy w < 4 h, do sprawdzenia przy implementacji):**
1. Przycisk „Wklej do czatu" generujący gotowy tekst zaproszenia z linkiem.
2. Wstępnie wypełniona przykładowa aktywność przy pierwszym wejściu, żeby organizator zobaczył ranking, zanim odpowiedzą inni.
3. Podgląd aktywności (tytuł i terminy, tylko odczyt) przed rejestracją dla osoby z ważnym tokenem zaproszenia; wymaga przeglądu bezpieczeństwa (dostęp po tokenie, bez danych osobowych).

## Critical Checkpoints (czerwone flagi z procedury)

- 🚩 Aha po > 5 minutach → **częściowo dotyczy ZGRANI** (A2 zależy od innych); łagodzimy przez A1.
- 🚩 Output wymaga wejścia w ustawienia → nie dotyczy (zgoda na AI jest osobnym krokiem, nie ustawieniem ukrytym).
- 🚩 Second return rate < 30% → do pomiaru.
- 🚩 Konwersja < 3% → do pomiaru; ewentualnie problem w journey, nie w cenie.
- 🚩 Tickety „jak tego używać?" → do obserwacji w pilotażu.
- 🚩 „Pretty, but not useful" → ryzyko estetyki bez wartości; prototyp UX jest dopracowany, wartość nie.

## Monitoring (po uruchomieniu)

```
Daily:   Landing→Rejestracja %, Rejestracja→A1 %, czas do A1 (min)
Weekly:  odpowiedzi uczestników bez przypomnienia %, D1 i D7 return %, Próba→Płatny %
Monthly: churn ekip %, adopcja funkcji, liczba spraw do obsługi na ekipę
```

## Anti-Patterns (dostosowane)

| Błąd | Dlaczego zawodzi | Poprawka w ZGRANI |
|---|---|---|
| Rejestracja → ustawienia → dopiero potem wartość | odejście przed wartością | od razu ekran ekipy i przycisk „Co robimy?" |
| Zaproś ekipę przed pierwszym sukcesem | solo nie widzi po co | najpierw A1 (Łowca), potem zaproszenia |
| Wymóg konta u zaproszonych | tarcie przy kroku 2 | podgląd przed rejestracją, głosowanie gościa (faza C, do przesunięcia) |
| System ról i uprawnień | przeciążenie | tylko właściciel i członek |
| Free forever + agresywne upselle | brak ścieżki do płatnego | próba 30 dni i jasny moment oferty |

## [RISKS]

- Wąskie gardło może leżeć gdzie indziej, niż zakładamy (np. w braku pomysłu, a nie w koncie).
- Cała mapa to hipotezy. Prawdziwe wąskie gardło pokaże dopiero pilotaż z pomiarem zdarzeń.
- Zależność sukcesu od innych osób oznacza, że ZGRANI nie ma „wartości dla pierwszego użytkownika" w pełni (test Solo-Dev: częściowo).

## Następny krok

`tech-stack-audit` i `resource-analysis` (zrobione) oraz `gtm-strategy`. **Kluczowe pytanie:** czy przesuwamy głosowanie gościa bez konta z fazy C do MVP, kosztem ok. 24–40 godzin?
