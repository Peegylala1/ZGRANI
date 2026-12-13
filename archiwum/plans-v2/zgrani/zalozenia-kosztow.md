# Założenia kosztów i wyniki — ZGRANI (załącznik)

*Stan: 30.11.2026. Załącznik do [resource-analysis.md](resource-analysis.md) i [monetization-strategy.md](monetization-strategy.md). Wszystkie liczby da się odtworzyć: `python3 ekonomia.py` w tym folderze. Dodany po przeglądzie, który wykazał, że wcześniejsze pliki powoływały się na skrypt spoza repozytorium i nie podawały pełnych założeń.*

## 1. Co jest faktem, a co założeniem

| Wielkość | Wartość | Status |
|---|---|---|
| Cena Haiku 5.5 (wejście / wyjście, za 1 mln tokenów) | $0,10 / $0,50 | cennik sprawdzony 28.11.2026 ([źródło](https://docs.claude.com/en/docs/about-claude/pricing)); niezależnie zgodna z lokalną dokumentacją według przeglądu z 30.11.2026 |
| Cena Sonnet 5.5 | $2 / $10 | jak wyżej |
| Powyżej 100 tys. tokenów w prompcie Haiku liczy wszystko drożej ($0,50 / $2,50) | nasze prompty ok. 15 tys. | jak wyżej; trzymamy się agregatów, nie całej historii |
| Wyszukiwanie w sieci | $10 za 1000 | cennik 28.11.2026; **obsługa przez Haiku 5.5 niezweryfikowana** (sprawdzić w Models API) |
| Kurs | 4,0 zł za $ | **założenie** |
| Hosting + domena | 80 zł + 5 zł miesięcznie | **założenie** |
| Opłata płatnicza | 1,5% + 1 zł | **założenie** (stawka z serwisu zewnętrznego, do potwierdzenia u operatora); alternatywnie 2,9% + $0,30 (stawka z szablonu wykładowcy), obie liczone poniżej |
| Licencja komercyjna pogody (faza B) | $29 miesięcznie | **do potwierdzenia mailem** u dostawcy; nie dotyczy MVP |
| Użycie na ekipę Plus | Łowca 12, Strażnik 30, Plan B 12 uruchomień miesięcznie | **założenie** (limity planu) |
| Tokeny Łowcy | 15 tys. wejścia, 1 tys. wyjścia | **założenie ostrożne** (wyniki wyszukiwania liczą się jako wejście); do pomiaru z `agent_runs` |
| Tokeny Strażnika | 1,5 tys. wejścia, 0,5 tys. wyjścia | **założenie** |
| Tokeny Planu B | jak Łowca, 1 wyszukiwanie | **założenie ostrożne** |
| Użycie na ekipę Free | 3 uruchomienia miesięcznie, liczone jak Łowca (najdroższy) | **założenie** |

## 2. Dwa zakresy: MVP i faza B

Poprzednie wersje liczyły jedną kwotę (z Planem B i wyszukiwaniem w sieci), mimo że obie rzeczy są poza MVP. Teraz osobno:

| Zakres | Co liczymy |
|---|---|
| **MVP** | Łowca **bez wyszukiwania w sieci** (katalog, link, oEmbed) i Strażnik; **bez Planu B** |
| **Faza B** | Łowca z wyszukiwaniem (1 lub 2 na uruchomienie), Plan B z 1 wyszukiwaniem, Strażnik |

## 3. Koszt AI na jedną ekipę Plus miesięcznie (limity wyczerpane)

| Model | MVP | Faza B, 1 wyszukiwanie | Faza B, 2 wyszukiwania |
|---|---|---|---|
| Haiku 5.5 | **0,14 zł** | 1,20 zł | 1,68 zł |
| Sonnet 5.5 | **2,88 zł** | 5,76 zł | 6,24 zł |

Koszt jednostkowy jednego uruchomienia ($): Łowca bez wyszukiwania 0,002 (Haiku) i 0,040 (Sonnet); z 1 wyszukiwaniem 0,012 i 0,050; Strażnik 0,0004 i 0,008; Plan B 0,012 i 0,050.

## 4. Marża i próg opłacalności (cena 30 zł, opłata 1,5% + 1 zł = 1,45 zł)

| Wariant | Marża z ekipy | Próg bez pogody (koszty stałe 85 zł) | Próg z pogodą (koszty stałe ok. 201 zł) |
|---|---|---|---|
| Haiku, MVP | 28,41 zł | 3 ekipy | nie dotyczy |
| Haiku, faza B, 1 wyszukiwanie | 27,35 zł | 4 | 8 |
| Haiku, faza B, 2 wyszukiwania | 26,87 zł | 4 | 8 |
| Sonnet, MVP | 25,67 zł | 4 | nie dotyczy |
| Sonnet, faza B, 1 wyszukiwanie | 22,79 zł | 4 | 9 |
| Sonnet, faza B, 2 wyszukiwania | 22,31 zł | 4 | **10** |

**Poprawka względem wcześniejszej wersji:** wcześniej podawaliśmy „próg 4 (8) ekip" tylko dla Haiku. Przy Sonnecie i 2 wyszukiwaniach próg z komercyjną pogodą to 10 ekip. Model nie jest jeszcze wybrany (ADR-007), więc podajemy oba.

**Wrażliwość na opłatę płatniczą:** przy stawce z szablonu (2,9% + $0,30 = 2,07 zł) marża dla Haiku, faza B wynosi 26,73 zł, a próg nadal 4 ekipy (bez pogody). Opłata nie jest więc zmienną decydującą; decyduje cena i liczba płacących.

## 5. Ekipy na planie Free

Wcześniejszy próg pomijał koszt AI ekip, które nie płacą. Przy wyczerpanym limicie (3 uruchomienia miesięcznie) jedna ekipa Free kosztuje:

| Model | MVP | Z 1 wyszukiwaniem | Z 2 wyszukiwaniami |
|---|---|---|---|
| Haiku | 0,02 zł | 0,14 zł | 0,26 zł |
| Sonnet | 0,48 zł | 0,60 zł | 0,72 zł |

Wpływ na próg opłacalności (Sonnet, faza B, 1 wyszukiwanie, marża 22,79 zł, koszty stałe 85 zł): przy 0 ekipach Free próg to 4 płacące ekipy; przy 50 Free (dodatkowo 30 zł miesięcznie) 6; przy 200 Free (120 zł) 9; przy 500 Free (300 zł) 17. **Liczba ekip Free jest nieznana**, więc to wrażliwość, nie prognoza. Obrona: limit 3 uruchomień i twardy limit wydatków w konsoli dostawcy.

## 6. Czego te liczby nie obejmują

- **Wartości czasu autorki** (200–250 h pracy, patrz [mvp-scoping.md](mvp-scoping.md)).
- **Podatków i składek**, formy działalności, kosztów księgowości.
- **Kosztów jednorazowych** (domena z góry, konsultacje, znak towarowy): brak danych.
- **Czasu supportu** (patrz [resource-analysis.md](resource-analysis.md), założenie robocze).
- **Rzeczywistego zużycia tokenów:** to założenia; po tygodniu pilotażu podmienić na pomiar z `agent_runs`.

## 7. Hosting względem czerwonej linii

Procedura `mvp-scoping` mówi „hosting poniżej 20 USD miesięcznie". Przy kursie 4,0: hosting 80 zł = **$20,00** (równo na granicy, nie poniżej), a z domeną 85 zł = **$21,25** (powyżej). To założenie jest ostrożne; na planach darmowych hosting może kosztować 0 zł, ale ich warunki użycia komercyjnego nie były sprawdzane. Do rozstrzygnięcia w ADR-006.

## [RISKS]

- Użycie tokenów to założenia; rzeczywiste zużycie może być wyższe (dłuższe pętle narzędzi, większy kontekst).
- Ceny i warunki dostawców mogą się zmienić; kurs i koszty stałe to założenia.
- Liczba ekip Free jest nieznana, a każda kosztuje.
- Wyniki nie uwzględniają czasu autorki, podatków ani supportu.

## Następny krok

Po tygodniu pilotażu podmienić założenia na pomiar z `agent_runs` i przeliczyć `ekonomia.py`. **Kluczowe pytanie:** który model (Haiku 5.5 czy Sonnet 5.5) daje wystarczającą jakość Łowcy w teście 20 zestawów (ADR-007), skoro różnica kosztu to 2–5 zł na ekipę miesięcznie?

