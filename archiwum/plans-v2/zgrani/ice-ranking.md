# ICE Ranking — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Wzór: `ICE = (Impact × Confidence × Ease) / 10`, skala 0–100. Progi: High ≥ 60, Medium 30–59, Low < 30.*

> **Oceny są hipotezami autorki i asystenta, a nie pomiarem.** Nie przeprowadzono jeszcze żadnej rozmowy z użytkownikiem. Wszystkie wyniki trzeba przeliczyć po rozmowach discovery. Zgodnie z procedurą: gdy Confidence < 5, podajemy brakujące dane.

## Ranking

| # | Wariant (patrz [idea-generation.md](idea-generation.md)) | I | C | E | ICE | Priorytet |
|---|---|---|---|---|---|---|
| 1 | B — „Termin i deklaracje" (rdzeń bez AI) | 4 | 5 | 8 | **16,0** | Low |
| 2 | A — ZGRANI pełny (Plus 30 zł) | 5 | 3 | 5 | **7,5** | Low |
| 3 | C — Łowca pomysłów (micro-SaaS) | 4 | 3 | 6 | **7,2** | Low |
| 4 | D — B2B planer wydarzeń integracyjnych | 6 | 2 | 4 | **4,8** | Low |

**Wniosek:** żaden wariant nie osiąga Medium. Najwyżej wypada wariant B, bo ma najwyższe Confidence (popyt na wybór terminu jest udowodniony istnieniem narzędzi) i najwyższe Ease, choć najniższy Impact (zatłoczony rynek). Wariant A, czyli obecny ZGRANI, wypada niżej, bo dokłada AI i płatność, a żadnego z tych elementów nie udowodniono. To nie jest wyrok na projekt: Confidence rośnie po rozmowach, a wtedy wynik trzeba policzyć od nowa.

## Wyniki w wymaganym formacie

```json
{
  "idea": "A — ZGRANI pełny: aplikacja webowa, w której ekipa znajomych ustala co, kiedy i kto, z Copilotem AI; płatny plan Plus 30 zł miesięcznie za ekipę",
  "impact": 5,
  "confidence": 3,
  "ease": 5,
  "ice_score": 7.5,
  "priority": "Low",
  "rationale": [
    "Impact 5: problem występuje często, ale wartość dla płatnika jest umiarkowana, a darmowe alternatywy istnieją.",
    "Confidence 3: znamy konkurentów i koszty AI, ale nie mamy żadnych danych od użytkowników ani o gotowości zapłaty.",
    "Ease 5: pełny zakres MVP szacowany na 200 h (wariant W3, patrz mvp-scoping.md) dla doświadczonego dewelopera, a autorka jest początkująca."
  ],
  "top_assumptions": [
    "Organizatorzy ekip chcą jednego miejsca na co, kiedy i kto, a nie tylko ankiety terminów.",
    "Organizator zapłaci 30 zł miesięcznie za ekipę.",
    "Uczestnicy założą konta, żeby odpowiedzieć na zaproszenie."
  ],
  "recommended_next_steps": [
    {"action": "10 rozmów discovery z organizatorami ekip (skrypt w icp-persona.md), w tym 3 pytania o cenę", "time_estimate": "ok. 10 h w 2 tygodnie", "cost_estimate": "ok. 0 zł"},
    {"action": "Landing page z listą oczekujących i trzema wariantami ceny", "time_estimate": "ok. 6 h", "cost_estimate": "ok. 0 zł (domena do ustalenia)"},
    {"action": "Pilotaż 4 ekip z progami sukcesu z mvp-scoping.md", "time_estimate": "2 tygodnie po zbudowaniu MVP", "cost_estimate": "AI ok. 5–23 zł w całym pilotażu przy wyczerpanych limitach, zależnie od modelu"}
  ]
}
```

```json
{
  "idea": "B — Termin i deklaracje: prosta, darmowa ankieta terminów z deklaracjami i kalendarzem ekipy po polsku, AI jako opcjonalny dodatek",
  "impact": 4,
  "confidence": 5,
  "ease": 8,
  "ice_score": 16.0,
  "priority": "Low",
  "rationale": [
    "Impact 4: rynek zatłoczony (Doodle, Rallly, When2meet), niska gotowość zapłaty.",
    "Confidence 5: popyt udowodniony istnieniem narzędzi, ale nie nasz popyt na naszą wersję.",
    "Ease 8: rdzeń bez AI (konto, aktywności, kalendarz, ranking) to 54 h w mapie MVP, bez interfejsu, testów i wdrożenia; z nimi wariant W0 to 136 h."
  ],
  "top_assumptions": [
    "Polskojęzyczna prostota wystarczy, by ekipy wybrały nowe narzędzie zamiast When2meet.",
    "Da się monetyzować dodatkiem AI przy darmowym rdzeniu."
  ],
  "recommended_next_steps": [
    {"action": "Zapytać w rozmowach, czego brakuje w obecnie używanym narzędziu do terminów", "time_estimate": "w ramach 10 rozmów", "cost_estimate": "0 zł"},
    {"action": "Zbudować rdzeń (kroki 1–3 planu) jako pierwszą wersję i uruchomić pilotaż", "time_estimate": "ok. 54 h samego rdzenia; z interfejsem, testami, bezpieczeństwem i wdrożeniem 136 h (W0)", "cost_estimate": "hosting wg założeń"}
  ]
}
```

```json
{
  "idea": "C — Łowca pomysłów jako micro-SaaS: 3 konkretne propozycje aktywności dopasowane do okolicy, budżetu i liczby osób",
  "impact": 4,
  "confidence": 3,
  "ease": 6,
  "ice_score": 7.2,
  "priority": "Low",
  "rationale": [
    "Impact 4: szeroki target, ale konkurują darmowe aplikacje AI do planowania i zwykłe wyszukiwarki.",
    "Confidence 3: brak danych, czy polscy użytkownicy chcą takiego narzędzia i czy zapłacą.",
    "Ease 6: jedna funkcja, ale jakość pomysłów zależy od katalogu i testów jakości."
  ],
  "top_assumptions": [
    "Pomysły z katalogu i linków są lepsze niż to, co daje zwykła wyszukiwarka lub czat z AI.",
    "Użytkownik zapłaci za pomysły, a nie tylko za termin."
  ],
  "recommended_next_steps": [
    {"action": "Test jakości: 20 zestawów testowych dla Łowcy i ocena trafności przez 5 osób", "time_estimate": "ok. 8 h", "cost_estimate": "kilka zł API"}
  ]
}
```

```json
{
  "idea": "D — B2B planer wydarzeń integracyjnych dla kół naukowych, klubów i małych firm",
  "impact": 6,
  "confidence": 2,
  "ease": 4,
  "ice_score": 4.8,
  "priority": "Low",
  "rationale": [
    "Impact 6: wyższa potencjalna wartość na klienta, o ile organizacje płacą.",
    "Confidence 2: zero danych o rynku, budżetach i procesie zakupowym.",
    "Ease 4: sprzedaż organizacjom i wymagania (role, faktury) są poza zasięgiem początkującej osoby."
  ],
  "top_assumptions": [
    "Organizacje mają budżet na narzędzie do wydarzeń integracyjnych.",
    "Da się je pozyskać bez zespołu sprzedaży."
  ],
  "recommended_next_steps": [
    {"action": "2–3 rozmowy z organizatorami wydarzeń w kołach naukowych lub małych firmach (opcjonalnie, po rozmowach dla A–C)", "time_estimate": "ok. 3 h", "cost_estimate": "0 zł"}
  ]
}
```

## Warunki ponownej oceny (wszystkie warianty Low)

- **Główna bariera:** brak danych o użytkownikach (Confidence 2–5).
- **Co sprawdzić najpierw** (lista brakujących danych przy Confidence < 5):
  1. czy organizatorzy faktycznie odczuwają ból w tej skali i jak teraz organizują spotkania,
  2. czy zapłacą i ile (3 warianty ceny),
  3. czy uczestnicy założą konto, żeby odpowiedzieć.
- **Kiedy przeliczyć:** po 10 rozmowach i po pilotażu.
- **Progi do awansu na Medium (≥ 30):** wariant A osiągnie je np. przy Impact 7, Confidence 7, Ease 7 (34,3). Przy Impact 6, Confidence 7, Ease 7 wynik to 29,4, czyli **nadal Low** (poprzednia wersja błędnie podawała to jako przykład awansu). Potrzebne jest więc Confidence ok. 7, a to wymaga danych, nie zmiany opisu.
- **TAM/SAM (szablon wymaga ich przy ocenie Impact):** **brak danych**. Nie mamy liczby ekip ani organizatorów w Polsce. Metoda: z rozmów discovery (odsetek osób, które same organizują spotkania w grupie) i z publicznych statystyk liczby osób w docelowym wieku; bez tego Impact jest oceną jakościową, stąd Confidence 2–5.

## [RISKS]

- Oceny subiektywne, bez danych. Ryzyko pozornej precyzji: wynik z jedną cyfrą po przecinku nie oznacza dokładności.
- Wariant B może wygrać ICE i jednocześnie być najmniej atrakcyjny biznesowo (zatłoczony rynek).
- Ocena Ease zakłada doświadczonego dewelopera; dla początkującej będzie niższa.

## Następny krok

Rozmowy discovery (10), potem ponowne ICE. **Kluczowe pytanie:** który wariant chcesz zweryfikować w pierwszej turze rozmów?
