# Ranking ICE — warianty ZGRANI

*Stan: 13.12.2026. Procedura: `ice-ranking`. Pomysł pochodzi od autorki, więc porównujemy **trzy warianty jego zakresu**, a nie różne pomysły. Wzór: ICE = (Impact × Confidence × Ease) / 10. Progi: High ≥ 60, Medium 30–59, Low < 30. Confidence jest niskie we wszystkich wariantach, bo nie ma jeszcze żadnych danych od użytkowników.*

## Podsumowanie

| Wariant | Impact | Confidence | Ease | ICE | Priorytet |
|---|---|---|---|---|---|
| A. Tylko wyjścia na miasto (bilety, prowizje) | 6 | 3 | 6 | 10,8 | Low |
| B. Tylko spotkania w domu (rolki, DIY, przepisy) | 4 | 4 | 7 | 11,2 | Low |
| **C. Dom + wyjścia (wybrany, opis 5.1)** | 7 | 3 | 5 | **10,5** | Low |

**Wniosek:** wszystkie warianty są Low, a różnice (10,5–11,2) mieszczą się w niepewności ocen. ICE nie rozstrzyga więc wyboru. Wariant C wybrano jako decyzję produktową autorki (aplikacja ma być atrakcyjna, a nie zarabiać na każdej funkcji) z uzasadnieniem w [kill-the-idea.md](kill-the-idea.md). Po concierge oceny należy powtórzyć: Confidence jest jedyną oceną, która może wyraźnie wzrosnąć.

## Wynik w formacie procedury (wariant C)

```json
{
  "idea": "ZGRANI: ekipa znajomych zapisuje rolki z TikToka i Instagrama, wybiera spotkanie w domu lub wyjście, ustala termin i listę osób; przy wyjściach bilety od partnerów; agent AI proponuje opcje",
  "impact": 7,
  "confidence": 3,
  "ease": 5,
  "ice_score": 10.5,
  "priority": "Low",
  "rationale": [
    "Impact 7: łączy częste użycie (spotkania w domu) z jedynym źródłem przychodu (wyjścia); rozmiar rynku w Polsce: brak danych.",
    "Confidence 3: zero rozmów i zero partnerów; związek nawyku z rezerwacjami to hipoteza.",
    "Ease 5: MVP ok. 95 h z pomocą AI (180 h bez), plan 5 tygodni (mvp-scoping.md); agent AI i podgląd rolek dodają złożoność."
  ],
  "top_assumptions": [
    "Ekipy zapiszą rolki w ZGRANI zamiast tylko w czacie.",
    "Ekipy, które planują w ZGRANI spotkania domowe, użyją go także przy płatnych wyjściach.",
    "Istnieje program partnerski lub lokalne miejsce z mierzalną prowizją."
  ],
  "recommended_next_steps": [
    {"action": "10 rozmów z organizatorami spotkań w ekipach", "time_estimate": "2 tygodnie", "cost_estimate": "0 zł"},
    {"action": "Concierge dla 3 ekip z ręcznymi propozycjami i linkiem partnera", "time_estimate": "1 miesiąc", "cost_estimate": "0 zł"},
    {"action": "Zapytanie o warunki 1 programu partnerskiego i 1 lokalnego miejsca", "time_estimate": "2 tygodnie, równolegle", "cost_estimate": "0 zł"}
  ]
}
```

## Wymagane przy Confidence < 5: brakujące dane

1. Czy ekipy wysyłają sobie rolki z pomysłami i jak często (rozmowy).
2. Czy ekipy wrócą do narzędzia po pierwszym spotkaniu (concierge).
3. Stawka prowizji i konwersja do rezerwacji (partner).

## [RISKS]

- Oceny 1–10 są subiektywne; przy braku danych łatwo dobrać je pod wybrany wariant.
- Niski ICE oznacza, że projekt jest dziś przede wszystkim hipotezą do sprawdzenia.

## Następny krok

Rozmowy i concierge, potem ponowny ranking.

**Kluczowe pytanie:** który z trzech wariantów concierge potwierdzi jako ten, do którego ekipy wracają?
