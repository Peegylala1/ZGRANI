# Kill the Idea (pre-mortem) — ZGRANI

*Stan: 13.12.2026. Procedura: `kill-the-idea`. Ocena opisu w wersji 5.1 ([opis-aplikacji.md](opis-aplikacji.md)). Zapis łączy dwa niezależne stres-testy agenta `saas-architect` w VS Code (wersje 4 i 5 opisu) z oceną autorki. Postawa procedury: „ten projekt upadnie w ciągu 6 miesięcy”, więc szukamy dowodów na porażkę.*

## Historia werdyktów

| Wersja opisu | Kierunek | Werdykt |
|---|---|---|
| 1–2 (28–30.11) | ekipy znajomych, abonament 30 zł za ekipę | PIVOT (jako biznes bliżej ABANDON) |
| 3 (02.12) | organizator wyjazdu z zaliczkami | PIVOT; odrzucona przez autorkę, bo zmieniała istotę pomysłu |
| 4 (03.12) | rolki → spotkanie, dom + wyjścia, prowizje | PIVOT |
| 5 i 5.1 (05–13.12) | jak 4 + jeden rezultat, zawężony pilotaż, mniejsze MVP, bramka przed budową | **PIVOT z warunkami** (opis poniżej) |

## Pięć filtrów (wersja 5.1)

| Filtr | Ryzyko | Uzasadnienie |
|---|---|---|
| **Distribution Hell** | wysokie | Treści na TikToku/Instagramie i zaproszenia z linku mogą dać zasięg, ale zapisy na listę nie dowodzą regularnego użycia; partnerzy jako kanał to hipoteza. |
| **Feature, Not a Product** | średnio-wysokie | Ścieżka „rolka → decyzja → termin → bilety” jest czymś więcej niż funkcją, ale jej elementy da się zastąpić czatem, kalendarzem i kolekcjami. |
| **Support Trap** | średnie | Zakupy i reklamacje obsługuje partner; kalendarz jako eksport jednym kliknięciem. Zostaje obsługa kont, linków i agenta. |
| **Nice-to-Have** | wysokie | Ginące pomysły i odkładane spotkania to frustracja, nie strata pieniędzy; nie wiadomo, czy wystarczy, by zmienić nawyk. |
| **Zero-Moat** | wysokie | Funkcje i agenta łatwo skopiować; przewaga (historia ekip, lokalni partnerzy) buduje się powoli. |

## 🚩 Red Flags

1. **Dwa zachowania w jednym modelu:** darmowe spotkania domowe mają budować nawyk, a wyjścia dawać prowizję. Związek między nimi to hipoteza.
2. **Niepotwierdzona ekonomika:** stawki prowizji i konwersja do rezerwacji są nieznane.
3. **Krytyczne założenie adopcji:** ekipa musi zapisywać rolki w osobnym miejscu zamiast w czacie.
4. **Walidacja mierzy zainteresowanie, a nie przychód**, dopóki concierge nie obejmie prawdziwych rezerwacji (uzupełnione w wersji 5.1).

## ⚠️ Yellow Flags

1. Próba 3 ekip w concierge jest za mała, by przesądzać o popycie.
2. Progi testów są propozycją, nie benchmarkiem.
3. Zmiany zasad TikToka i Instagrama mogą utrudnić podgląd linków.
4. Agent AI jest wymogiem projektu; jego wartość dla głównej hipotezy trzeba sprawdzić (w concierge propozycje robi ręcznie autorka).

## 💀 Death Scenario (po 6 miesiącach)

Kilka ekip przechodzi concierge, ale po pierwszym spotkaniu wraca do czatu. Treści w mediach społecznościowych dają zapisy, a nie regularne użycie. Program partnerski działa, lecz przez link przechodzi niewiele rezerwacji. Utrzymanie aplikacji i tworzenie treści zabierają czas, a prowizje nie pokrywają nawet hostingu. Aplikacja działa, ale bez powtarzalnego użycia i bez kanału wzrostu.

## 📉 Werdykt: **PIVOT z warunkami**

Problem jest realny, a wersja 5.1 zawęża pilotaż, odchudza MVP i wprowadza bramkę przed budową. Werdykt nie może być lepszy bez danych: procedura z założenia nie daje PROCEED WITH CAUTION samemu opisowi. Agent w VS Code wskazał, że PROCEED WITH CAUTION będzie uzasadnione dla małego MVP po spełnieniu warunków poniżej.

### Warunki przejścia na PROCEED WITH CAUTION

1. Concierge: co najmniej 2 z 3 ekip same dodają rolki i ustalają co najmniej 2 spotkania w miesiącu.
2. Partner: konkretne warunki prowizji z jednego programu partnerskiego albo kod rabatowy jednego lokalnego miejsca z mierzeniem rezerwacji.
3. Ścieżka do rezerwacji: co najmniej 1 zmierzona rezerwacja przez link lub kod partnera w czasie concierge (samo uzgodnienie warunków nie wystarcza).

Pełna tabela testów i bramka: [opis-aplikacji.md](opis-aplikacji.md), sekcja 9.

## Procedura wyjścia: co zostało zmienione, a czego świadomie nie zmieniamy

| Rada stres-testu | Decyzja | Uzasadnienie |
|---|---|---|
| Zawęzić odbiorcę | **przyjęte**: pilotaż tylko ekipy znajomych, jedno miasto (Szczecin) | rodziny i pary zostają w wizji |
| Ręczny test przed budową | **przyjęte**: concierge, bramka | — |
| Potwierdzić przychód przed budową | **przyjęte**: partner przed kodem | — |
| Wybrać tylko płatne wyjścia | **odrzucone** | spotkania domowe to istota pomysłu i źródło częstego użycia; ich związek z wyjściami sprawdzamy w concierge |
| Odłożyć agenta AI | **odrzucone** | agent jest wymogiem projektu; w concierge jego rolę pełni ręcznie autorka, w MVP jest tylko jeden agent |

**Bezpieczniejsza alternatywa (gdyby warunki nie zostały spełnione):** ZGRANI skupione na wyjściach grupowych z jednym lokalnym partnerem w Szczecinie (np. kino albo organizator jarmarku), z prowizją od każdej rezerwacji; spotkania domowe zostają jako darmowy dodatek. To ten sam problem z bardziej bezpośrednią drogą do przychodu.

## [RISKS]

- Największe niewiadome: zmiana nawyku ekip, przejście od darmowego użycia do rezerwacji, ekonomika prowizji.
- Oba stres-testy przeprowadził ten sam typ agenta na podstawie tekstu; żaden nie opiera się na danych z rynku.

## Następny krok

Rozmowy i concierge ([icp-persona.md](icp-persona.md), [gtm-strategy.md](gtm-strategy.md)); po wynikach ponowny `kill-the-idea`.

**Kluczowe pytanie:** czy w concierge ekipy wrócą do ZGRANI po pierwszym spotkaniu i czy choć jedna przejdzie od pomysłu do rezerwacji?
