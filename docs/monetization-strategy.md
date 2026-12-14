# Monetization Strategy — ZGRANI

*Stan: 14.12.2026. Procedura: `monetization-strategy`. **Wszystkie stawki i konwersje to założenia** do zastąpienia danymi z concierge i od partnerów.*

## 1. Audyt modelu

- **Jednostka wartości:** spotkanie, które się odbyło. Przychód powstaje tylko przy spotkaniach typu „wyjście” (bilet lub rezerwacja).
- **Kto płaci:** **nie użytkownik.** Płaci partner (platforma biletowa, kino, restauracja, jarmark) w formie prowizji od zakupu lub stałej kwoty za oznaczone oferty dla grup.
- **Cykl decyzji:** użytkownik nie podejmuje decyzji zakupowej o ZGRANI (aplikacja jest darmowa), tylko o konkretnym wyjściu; partner decyduje o współpracy w tygodniach lub miesiącach.

**Świadoma decyzja autorki:** spotkania domowe są w pełni darmowe. Aplikacja ma być atrakcyjna dla użytkowników, a nie zarabiać na każdej funkcji.

## 2. Architektura tierów (odstępstwo od standardu 3 poziomów)

Szablon zakłada trzy płatne poziomy dla użytkownika. W ZGRANI poziomy dotyczą źródeł przychodu:

| Poziom | Dla kogo | Co daje | Przychód | Kiedy |
|---|---|---|---|---|
| **Free** | wszystkie ekipy | wszystkie funkcje MVP, w tym Łowca z limitem uruchomień | 0 zł | od startu |
| **Partner afiliacyjny** | platformy biletowe z programami partnerskimi | ruch od grup gotowych kupić bilety | prowizja od sprzedaży (stawka: brak danych) | MVP |
| **Partner lokalny** | kina, restauracje, jarmarki, farmy w Szczecinie i okolicy (miasto pilotażu) | oznaczone oferty dla grup w propozycjach Łowcy | prowizja lub stała kwota (brak danych) | po pilotażu |
| (opcjonalnie) **Plus** | ekipy, które chcą więcej | np. więcej propozycji AI, dłuższa historia | abonament | tylko jeśli rozmowy pokażą popyt |

**Istniejące ścieżki do sprawdzenia:** eBilet opisuje współpracę z partnerami (osadzony sklep i oznaczone linki); programy partnerskie mają też m.in. Tiqets (atrakcje). Warunki i stawki: brak danych, do uzyskania przed budową.

## 3. Mechanizm konwersji

1. Ekipa wybiera wyjście (z rolki albo z propozycji Łowcy).
2. Przy ustalonym terminie widzi oznaczony link „Kup bilety” lub kod rabatowy partnera.
3. Kliknięcie jest zliczane w ZGRANI; zakup i zwroty obsługuje partner.

**Zasada zaufania:** oferty partnerów zawsze oznaczone „Partner”; Łowca nie może stawiać oferty partnera ponad pomysł, który lepiej pasuje ekipie.

## 4. Realistyczna projekcja (ilustracja na założeniach)

| Założenie | Wartość | Status |
|---|---|---|
| Wyjścia na aktywną ekipę miesięcznie | 1 | założenie |
| Osoby na wyjściu × cena biletu | 6 × 40 zł = 240 zł | założenie |
| Odsetek wyjść kupionych przez link ZGRANI | 30% | założenie |
| Prowizja | 5% | założenie (stawki: brak danych) |
| **Przychód na aktywną ekipę miesięcznie** | 240 × 30% × 5% = **3,60 zł** | wynik założeń |
| Koszt AI na ekipę miesięcznie (20 uruchomień Łowcy, ok. 8 tys. tokenów wejścia i 1,5 tys. wyjścia na uruchomienie, kurs 4 zł/$) | Haiku 5.5: ok. 0,12 zł; Sonnet 5.5: ok. 2,48 zł | ceny z cennika z 28.11.2026; zużycie tokenów: założenie; nie obejmuje dodatkowych wywołań Rozpakowywacza |
| Wyszukiwanie Zwiadowcy (3 zapytania/tydzień × 4,33 tygodnia, 10 USD/1000 zapytań, kurs 4 zł/$) | ok. 0,52 zł miesięcznie dla całej usługi | założenie; koszt tokenów Claude do obróbki wyników: brak danych |
| Koszty stałe po pilotażu (hosting, domena) | ok. 85 zł miesięcznie | założenie z poprzedniej analizy |
| **Znany koszt stały z wyszukiwaniem** | ok. 85,52 zł miesięcznie | wynik założeń; bez nieznanego kosztu tokenów Zwiadowcy |
| **Próg pokrycia znanych kosztów stałych** (Haiku; to **nie** jest próg rentowności projektu, bo nie wlicza pracy autorki) | ok. 25 aktywnych ekip (85,52 zł / 3,48 zł) | wynik założeń |

**Warianty (te same koszty stałe 85 zł, Haiku 5.5):**

| Wariant | Odsetek wyjść przez link | Prowizja | Przychód na ekipę | Próg pokrycia kosztów stałych |
|---|---|---|---|---|
| pesymistyczny | 10% | 3% | 0,72 zł | ok. 143 ekipy |
| bazowy | 30% | 5% | 3,60 zł | ok. 25 ekip |
| optymistyczny | 50% | 8% | 9,60 zł | ok. 10 ekip |

(Liczone jako 85,52 zł / (przychód − 0,12 zł kosztu AI), zaokrąglone w górę; wszystkie wejścia to założenia. Koszt wyszukiwania jest wspólnym kosztem stałym, a koszty tokenów Zwiadowcy i Rozpakowywacza nie są ujęte.)

**Wniosek:** w pilotażu przychód będzie praktycznie zerowy, a projekt utrzymuje się z darmowych planów usług. Model ma sens dopiero przy dziesiątkach aktywnych ekip w jednym mieście albo przy wyższej prowizji od lokalnych partnerów. Nie wliczono czasu autorki.

## 5. Blokady: gdzie tracimy pieniądze

- Ekipy, które spotykają się tylko w domu, nie generują przychodu (świadomie).
- Rezerwacja poza linkiem ZGRANI (ktoś kupi bezpośrednio) nie daje prowizji.
- Programy partnerskie mogą mieć progi wypłat i wymagać działalności gospodarczej.

## 6. Go-Live Checklist

- [ ] Warunki co najmniej 1 programu partnerskiego (stawka, okres przypisania, wypłaty)
- [ ] Oznaczenie ofert partnerów zgodne z prawem dotyczącym reklamy
- [ ] Forma działalności dla przychodu z prowizji (do sprawdzenia; nie jest to porada prawna)
- [ ] Limit wydatków na API w konsoli dostawcy modelu
- [ ] Zliczanie kliknięć w linki partnerów

## 7. Operacyjne Red Lines

- Brak płatności od użytkowników w MVP; ZGRANI nie przechowuje pieniędzy.
- Oferta partnera nigdy nie jest pokazana jako neutralna rekomendacja.
- Odstępstwo od szablonu („działająca płatność” w MVP i minimum $9–10): ZGRANI nie sprzedaje subskrypcji, więc te progi nie mają zastosowania; do potwierdzenia z prowadzącym.

## [RISKS]

- Stawki prowizji i konwersja są nieznane; projekcja to ilustracja, nie prognoza.
- Model wymaga skali, której pilotaż nie da.
- Partnerzy mogą zmienić lub zamknąć programy.
- Nowe wywołania Rozpakowywacza i przetwarzanie katalogu Zwiadowcy zwiększają koszt tokenów; zużycie i koszt: brak danych.
- Koszt wyszukiwania 0,52 zł/mies. opiera się na 3 zapytaniach tygodniowo i podanej stawce 10 USD/1000; liczba zapytań oraz aktualna stawka wymagają weryfikacji.

## Źródła

- Ceny modeli Claude (Haiku 5.5 $0,10 / $0,50, Sonnet 5.5 $2 / $10 za milion tokenów), stan 28.11.2026: https://docs.claude.com/en/docs/about-claude/pricing
- Wyszukiwanie Zwiadowcy: 10 USD/1000 zapytań według stawki przekazanej do tej analizy; do niezależnego sprawdzenia w aktualnym cenniku Claude. Założenie wolumenu: 3 zapytania na jedno cotygodniowe uruchomienie (w MVP 1 źródło, uruchamiane przyciskiem).
- eBilet, współpraca z partnerami: https://www.ebilet.pl/now/wspolpraca/ (stawek nie publikuje)
- Tiqets, program partnerski: https://www.tiqets.com/pl/program-partnerski/partner/ (stawek nie sprawdzono)
- Koszty stałe 85 zł: założenie z poprzedniej analizy (hosting ok. 80 zł + domena), niepotwierdzone cennikami

## Następny krok

Zapytanie o warunki 1 programu partnerskiego i rozmowa z 1 lokalnym miejscem; [gtm-strategy.md](gtm-strategy.md).

**Kluczowe pytanie:** jakie będą rzeczywiste koszty partnerów, wyszukiwania i dodatkowych wywołań AI przy tygodniowym katalogu oraz rozpakowywaniu rolek?
