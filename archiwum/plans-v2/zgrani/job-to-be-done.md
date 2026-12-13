# Job To Be Done — ZGRANI

*Stan: 30.11.2026. **Snapshoty poniżej to hipotezy autorki, a nie wywiady.** Nie zebrano żadnego Job Snapshotu z prawdziwego użytkownika (0 z 5–10). Pole Confidence 1–2 oznacza „opinia".*

## Summary

- **Hipoteza problemu:** ekipy tracą czas i energię na ustalanie, co robią i kiedy, rozmawiając w czatach.
- **Target ICP:** nieformalny organizator ekipy znajomych ([icp-persona.md](icp-persona.md)).
- **Top insight (z audytu konkurencji, nie z JTBD):** termin to zadanie dobrze obsłużone przez inne narzędzia, a „co robimy" jest zadaniem zagospodarowanym przez nowe aplikacje AI. Nie wiemy, które zadanie boli bardziej, bo nie rozmawialiśmy z użytkownikami.

## Job Snapshots (hipotetyczne, do zastąpienia prawdziwymi)

> Każdy snapshot to założenie autorki i asystenta o tym, jak mogłaby wyglądać sytuacja. Nie wolno ich cytować jako dowodu. Po rozmowach należy je zastąpić prawdziwymi.

### Snapshot H1 (hipoteza): „Ekipa znowu nie może się zgrać"
- **Context (kiedy):** organizator chce spotkać ekipę w weekend; w czacie pada kilka różnych terminów.
- **Motivation (dlaczego):** nie chce spędzić tygodnia na zbieraniu odpowiedzi.
- **Desired Outcome:** w ciągu doby wiadomo, kiedy, kto przyjdzie i co robimy.
- **Current Solution / Workaround:** czat, ewentualnie ankieta w komunikatorze lub narzędzie do terminów.
- **Barriers / Pain Points:** część osób nie odpowiada, odpowiedzi giną w czacie.
- **Trigger:** chęć spotkania lub zbliżająca się data (urodziny, koniec sesji).
- **Wartość (w liczbach):** brak danych.
- **Confidence:** 2.

### Snapshot H2 (hipoteza): „Nie wiemy, co robić"
- **Context:** ekipa ma wolny wieczór, ale nikt nie ma pomysłu poza „kino albo pizza".
- **Motivation:** chce czegoś nowego bez godziny szukania.
- **Desired Outcome:** 3 konkretne propozycje dopasowane do liczby osób i budżetu, które ekipa może zatwierdzić głosowaniem.
- **Current Solution:** wyszukiwarka, zapisane posty z TikToka i Instagrama, pomysły z głowy.
- **Barriers:** pomysły rozproszone, brak jednego miejsca, niepewność ceny i godzin.
- **Trigger:** wolny termin bez planu.
- **Wartość:** brak danych.
- **Confidence:** 2.

### Snapshot H3 (hipoteza): „Zapisałem to z TikToka i nic z tego nie wyszło"
- **Context:** osoba zapisuje post z ciekawym miejscem; po tygodniu nikt do niego nie wraca.
- **Motivation:** chce zamienić inspirację w plan.
- **Desired Outcome:** link zamienia się w propozycję gotową do głosowania w minutę.
- **Current Solution:** zapisane posty, wysyłanie linku na czat.
- **Barriers:** link ginie w czacie, brak decyzji.
- **Trigger:** zobaczony post.
- **Wartość:** brak danych.
- **Confidence:** 1.

## Syntetyczna Analiza (wstępna, na hipotezach)

- **Top 3 Jobs:** (1) ustalić termin dla ekipy, (2) wybrać, co robimy, (3) zamienić pomysł z mediów w plan.
- **Top 3 Desired Outcomes:** termin ustalony w ≤ 24 h (próg pilotażu), propozycja z linku w ≤ 1 min (próg w scenariuszu S2), brak „ganiania" (≥ 80% osób odpowiada bez przypomnienia).
- **Primary Pain Drivers:** rozproszenie rozmów, brak odpowiedzi, brak pomysłu. Wszystkie hipotezy.
- **Variability:** inaczej wygląda ekipa 4-osobowa (szybka decyzja) i 12-osobowa (konflikt terminów); inaczej ekipa stała i okazjonalna. Segmentacja do sprawdzenia w rozmowach.

## Opportunity Mapping

- **Core Job-to-be-Done (wybór jednego):** **„Zamienić »trzeba się kiedyś spotkać« w zapisany termin z potwierdzoną ekipą."** Uzasadnienie: to zadanie ma najwyższy Priority w [icp-persona.md](icp-persona.md) (224 i 192) i jest zadaniem, w którym popyt udowodniły istniejące narzędzia. „Co robimy" to zadanie wspierające, które różnicuje, ale samo nie jest podstawą płatności.
- **Minimum success criteria (które MVP musi spełnić):**
  1. ekipa ustala termin w aplikacji w ≤ 24 h bez wiadomości w czacie w co najmniej 3 z 4 ekip,
  2. co najmniej 80% zaproszonych zaznacza dostępność bez przypomnienia od człowieka,
  3. co najmniej połowa ocenionych szkiców Łowcy dostaje „Przydatne" (min. 20 ocen).
- **Quick experiments:** 10 rozmów discovery, landing page z listą oczekujących, concierge dla 3 ekip.

## Interview Script (7 pytań)

Pełny skrypt z dwoma pytaniami dodatkowymi jest w [icp-persona.md](icp-persona.md). Tu wersja skrócona:

1. Opowiedz mi o ostatnim razie, kiedy umawiałeś/aś ekipę.
2. Co wtedy dokładnie robiłeś/aś krok po kroku?
3. Co było najgorsze w tym procesie?
4. Jak poznasz, że to zadziałało?
5. Ile czasu i wiadomości to zajęło?
6. Czy próbowałeś/aś już czegoś innego? Dlaczego nie zadziałało?
7. Co byś zapłacił/a za prostsze rozwiązanie i w jakiej formie?

## [RISKS]

- **False positives:** ludzie deklarują potrzebę, a nie zapłacą (szczególnie za rzecz, która ma darmowe odpowiedniki).
- **Edge-case fragmentation:** jobs zbyt zależne od typu ekipy, by je uogólnić.
- **High manual work:** jeśli Łowca wymaga dużo pracy ręcznej (katalog, moderacja), nie skaluje się dla jednej osoby.
- **Hipotetyczne snapshoty mogą zostać omyłkowo potraktowane jako dowód.** Dlatego są oznaczone.

## MVP Scope (wniosek dla [mvp-scoping.md](mvp-scoping.md))

- **Essential:** jeden core flow realizujący Core JTBD (propozycja, głosowanie, ranking terminu, deklaracja) plus Łowca jako wsparcie.
- **Analytics:** time-to-first-value i % osób osiągających Desired Outcome.
- **Do not build yet:** enterprise, role i uprawnienia, integracje zewnętrzne poza koniecznymi.

## Metrics to Track

*Progi poniżej (3 z 4 ekip, 80%, 2 z 4 gotowych zapłacić) to **proponowane progi pilotażu**, a nie mierzone metryki wartości; metryk wartości z prawdziwych rozmów nadal brak (0 snapshotów).*

- **Activation:** % ekip, które ustalają termin w pierwszej sesji lub w 24 h.
- **Engagement:** powtórne użycie w tygodniu.
- **Monetization:** % ekip deklarujących gotowość zapłaty po sukcesie (min. 2 z 4 w pilotażu).
- **Efficiency:** liczba godzin ręcznej obsługi na ekipę.

## Checklista

- [ ] 5–10 wypełnionych Job Snapshotów (**0**)
- [ ] Co najmniej 2 przytoczone metryki wartości (czas, koszt): **brak danych**
- [x] Zidentyfikowany Core Job-to-be-Done (hipoteza)
- [x] 3 propozycje szybkich eksperymentów

## Next Steps

- **Sugerowany kolejny krok:** `mvp-scoping` (zrobiony) i rozmowy discovery, które zastąpią hipotetyczne snapshoty.
- **Szybki eksperyment:** landing page, formularz zapisu i wiadomość do 20 osób z kręgu znajomych znajomych (nie bezpośrednio znajomych).
- **Kluczowe pytanie:** które z trzech zadań (termin, pomysł, link w plan) boli Twojego rozmówcę najbardziej i jak teraz sobie z nim radzi?
