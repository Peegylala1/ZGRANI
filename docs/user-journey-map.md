# User Journey Map — ZGRANI

*Stan: 13.12.2026. Procedura: `user-journey-map`. Czasy to cele, nie pomiary. Ścieżka dotyczy organizatora; uczestnik ma skróconą ścieżkę (sekcja na końcu).*

## Success Metric (przed mapowaniem)

**Pierwsza wartość (Aha):** ekipa ma wybrany pomysł i ustalony termin w kalendarzu.
**Cel czasowy:** do 48 h od wysłania linku ekipie; po stronie organizatora pierwsza propozycja widoczna w ciągu 5 minut od wejścia na stronę.

Uwaga: wartość zależy od odpowiedzi innych osób, więc pełne Aha nie może nastąpić w minutę, jak w szablonie. Wczesne Aha dla samego organizatora: **tablica z pierwszą rolką i 3 propozycjami Łowcy** po kilku minutach.

## Mapa 7 punktów

| Etap | Cel czasowy | Co widzi i robi organizator | Ryzyko tarcia | Jak je zmniejszamy |
|---|---|---|---|---|
| 1. Landing | 0–30 s | hasło „Od rolki do spotkania”, przycisk „Załóż ekipę” | niejasne, czym różni się od czatu | krótki film z ekranami: rolka → głosowanie → termin |
| 2. Rejestracja | do 1 min | e-mail i link logowania (bez hasła) | porzucenie przy rejestracji | tylko e-mail; nazwa ekipy później |
| 3. Pierwsze dane | 1–3 min | wkleja link do rolki, dodaje notatkę, wybiera „dom” lub „wyjście” | brak rolki pod ręką | 3 przykładowe pomysły do wyboru |
| 4. Przetwarzanie | 15–20 s | Łowca przygotowuje 3 propozycje | czekanie, koszty AI | wskaźnik postępu, limit uruchomień |
| 5. Pierwsza wartość ⭐ | do 5 min od wejścia | tablica z rolką i 3 propozycjami, przycisk „Wyślij ekipie” | brak ekipy w aplikacji | link do wklejenia w czat ekipy |
| 6. Druga akcja | 1–3 dni | ekipa głosuje i zaznacza dostępność; aplikacja proponuje termin; każdy może dodać spotkanie do swojego kalendarza (plik .ics, bez automatycznej synchronizacji) | ekipa nie odpowiada | widoczny licznik odpowiedzi, w Tier 2 przypomnienia |
| 7. Konwersja | 7–30 dni | przy wyjściu: link do biletów partnera | brak oferty partnera w mieście | najpierw programy partnerskie platform; aplikacja i tak działa bez biletów |

**Odstępstwo od szablonu:** etap 7 w szablonie to przejście na płatny plan. W ZGRANI użytkownik nie płaci, więc „konwersja” oznacza przejście do rezerwacji u partnera.

## Ścieżka uczestnika (bez konta)

Link w czacie → strona ekipy z pomysłem → głos jednym kliknięciem → zaznaczenie dostępności → „Dodaj do kalendarza”. Cel: poniżej 1 minuty.

## Summary Metrics (cele)

- Wejście → założona ekipa: > 30%
- Założona ekipa → link wysłany ekipie: > 70%
- Link wysłany → co najmniej połowa ekipy odpowiada w 48 h: > 60%
- Ustalone spotkanie → kolejne ustalone w ciągu 14 dni: > 40%

Wszystkie wartości to propozycje, nie pomiary.

## Critical Checkpoints

- 🚩 Uczestnik musi zakładać konto: wyklucza ścieżkę bez konta.
- 🚩 Organizator nie wie, co wkleić: dlatego przykładowe pomysły.
- 🚩 Ekipa odpowiada w czacie zamiast w aplikacji: mierzymy w concierge.

## Monitoring po starcie

Dziennie: wejścia → ekipy, ekipy → link wysłany, czas do pierwszego terminu. Tygodniowo: ekipy wracające, spotkania ustalone, kliknięcia w linki partnerów.

## [RISKS]

- Pełna wartość zależy od innych osób, więc ścieżka jest dłuższa niż w typowym SaaS.
- Wejście z TikToka na telefonie: na iPhonie „Udostępnij” do aplikacji webowej nie działa jak w aplikacji natywnej, więc na start wklejanie linku (patrz [tech-stack-audit.md](tech-stack-audit.md)).

## Następny krok

[monetization-strategy.md](monetization-strategy.md).

**Kluczowe pytanie:** czy organizator wyśle link do ZGRANI do swojej ekipy po pierwszych 5 minutach?
