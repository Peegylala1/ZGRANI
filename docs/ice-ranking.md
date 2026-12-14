# Ranking ICE — warianty ZGRANI

*Stan: 14.12.2026. Procedura: `ice-ranking`. Pomysł pochodzi od autorki, więc porównujemy **trzy warianty jego zakresu**, a nie różne pomysły. Wariant C zaktualizowano do wersji 6. Wzór: ICE = (Impact × Confidence × Ease) / 10. Progi: High ≥ 60, Medium 30–59, Low < 30. Oceny są szacunkami; brak danych od użytkowników i brak testów technicznych.*

## Podsumowanie

| Wariant | Impact | Confidence | Ease | ICE | Priorytet |
|---|---|---|---|---|---|
| A. Tylko wyjścia na miasto (bilety, prowizje) | 6 | 3 | 6 | 10,8 | Low |
| B. Tylko spotkania w domu (rolki, DIY, przepisy) | 4 | 4 | 7 | 11,2 | Low |
| **C. Dom + wyjścia (wybrany, opis 6)** | 7 | 2 | 3 | **4,2** | Low |

**Wniosek:** wszystkie warianty są Low. Wariant C ma niższe Ease i Confidence po dodaniu kafelków z metadanymi, dwóch agentów, źródeł wydarzeń i share flow; 159 h z pomocą AI (plan „9 tygodni”) to niepomierzony szacunek. ICE nie rozstrzyga wyboru. Uwaga: „wariant C” w tym rankingu to zakres dom + wyjścia, a nie plan harmonogramu z mvp-scoping.md. Wariant C pozostaje decyzją produktową autorki (darmowe spotkania domowe budują częste użycie, wyjścia mają generować prowizje). Po concierge i testach technicznych oceny należy powtórzyć.

## Wynik w formacie procedury (wariant C, wersja 6)

```json
{
  "idea": "ZGRANI: ekipa znajomych zapisuje rolki, rozpakowuje je do kafelków z konkretami, głosuje, ustala i zatwierdza wstępny termin; Łowca dopasowuje rolki, dostępność i katalog publicznych wydarzeń budowany przez Zwiadowcę (w MVP 1 źródło, uruchamiany przyciskiem); użytkownicy nie płacą, przy wyjściach przychód ma pochodzić z prowizji partnerów",
  "impact": 7,
  "confidence": 2,
  "ease": 3,
  "ice_score": 4.2,
  "priority": "Low",
  "rationale": [
    "Impact 7: łączy częste użycie (spotkania w domu) z prowizją od wyjść; wpływ nowych kafelków na powroty i rozmiar rynku w Polsce: brak danych.",
    "Confidence 2: brak rozmów i partnerów; nie sprawdzono ekstrakcji, share flow ani dostępu do źródeł Zwiadowcy.",
    "Ease 3: MVP szacowany na ok. 159 h z pomocą AI (274 h bez), plan autorki 9 tygodni po ok. 18 h; dwa agenty, share flow i źródło wydarzeń dodają złożoność."
  ],
  "top_assumptions": [
    "Ekipy zapiszą rolki w ZGRANI zamiast tylko w czacie.",
    "Ekipy, które planują w ZGRANI spotkania domowe, użyją go także przy płatnych wyjściach.",
    "Istnieje program partnerski lub lokalne miejsce z mierzalną prowizją.",
    "Publiczne źródło (w MVP 1, później 2–3) pozwala na stabilny, zgodny z ich zasadami odczyt danych wydarzeń.",
    "Rozpakowywacz poprawnie wyciąga pola na tyle często, by oszczędzić czas mimo ręcznych korekt."
  ],
  "recommended_next_steps": [
    {"action": "10 rozmów z organizatorami spotkań w ekipach", "time_estimate": "2 tygodnie", "cost_estimate": "0 zł"},
    {"action": "Concierge dla 3 ekip: ręczne kafelki, terminy i link partnera", "time_estimate": "1 miesiąc", "cost_estimate": "0 zł"},
    {"action": "Potwierdzenie zasad 1 źródła i test share flow na Androidzie/iOS przed budową", "time_estimate": "do oszacowania po wyborze źródeł i urządzeń", "cost_estimate": "brak danych"}
  ]
}
```

## Wymagane przy Confidence < 5: brakujące dane

1. Czy ekipy wysyłają sobie rolki i czy po pierwszym spotkaniu wrócą (rozmowy i concierge).
2. Stawka prowizji i konwersja do rezerwacji (partner).
3. Czy dostęp do źródeł wydarzeń i share flow jest technicznie oraz regulaminowo wykonalny.
4. Jaka jest jakość Rozpakowywacza i koszt tokenów dwóch procesów AI.

## [RISKS]

- Oceny 1–10 są subiektywne; przy braku danych łatwo dobrać je pod wybrany wariant.
- Niski ICE oznacza, że projekt jest dziś przede wszystkim hipotezą do sprawdzenia; dodatkowe funkcje zwiększają koszt i nie stanowią dowodu na większy popyt.

## Następny krok

Rozmowy i concierge, potem ponowny ranking.

**Kluczowe pytanie:** czy autorka chce najpierw zwalidować ręcznie wartość nowych kafelków i terminów, zanim podejmie decyzję o dwóch agentach i Zwiadowcy?
