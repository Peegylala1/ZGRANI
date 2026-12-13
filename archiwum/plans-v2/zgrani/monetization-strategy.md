# Monetization Strategy — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). To **plan cenowy**, nie prognoza przychodu. Procedura wymaga jednostki wartości, tierów i mechanizmu konwersji. Ceny konkurentów pochodzą z opisów w sklepach i serwisach (do weryfikacji, patrz [competitor-audit.md](competitor-audit.md)), a kurs 4,0 zł za dolara to założenie. Płatności nie są jeszcze zbudowane, a ich uruchomienie wymaga decyzji prawnych (ADR-009).*

## Market Context

- **Target:** organizator ekipy znajomych (hipoteza).
- **Buyer:** ten sam organizator; użytkownikami są pozostałe osoby w ekipie (do 12), które nie płacą.
- **Purchase behavior:** zakup impulsywny, indywidualny, z prywatnego budżetu. Brak danych o gotowości zapłaty.
- **ACV (obecna hipoteza):** 300–360 zł na ekipę rocznie (plan roczny 300 zł, miesięczny 30 zł).
- **Competitive pricing** (ceny z opisów, kurs 4,0 zł za $, wszystko do weryfikacji):

| Konkurent | Model | Cena | Rocznie w zł (ok.) |
|---|---|---|---|
| TRIPTI.ai | jednorazowo, na stałe (Circle Boost) | $14,99 | 60 zł jednorazowo |
| TRIPTI.ai | za wydarzenie (Event Boost) | $2,99 | 12 zł za wydarzenie |
| NextMove | rocznie (Pro) | $29,99 | 120 zł |
| Rallly | Pro, za miejsce | $6 miesięcznie albo $84 rocznie (kwoty się nie składają: 12 × $6 = $72; do weryfikacji) | 288–336 zł za miejsce |
| Doodle | za miejsce, płatność roczna | ok. $7 miesięcznie (jedno źródło) albo $15 (drugie) | 336 zł albo 720 zł za miejsce |
| Partiful, Howbout (core), Cobble, When2meet | core darmowy | 0 | 0 zł |
| **ZGRANI Plus** | **za ekipę** | **30 zł miesięcznie** | **360 zł (300 zł w planie rocznym)** |

**Wniosek (poprawiony po przeglądzie):** ZGRANI Plus mieści się w zakresie cen **płatnego miejsca** w narzędziach do wyboru terminu (Rallly, Doodle), więc nie jest od nich wyraźnie droższy, i płaci się za całą ekipę, a nie za osobę. Jest jednak **2,5–3 razy droższy od NextMove i 5–6 razy od TRIPTI.ai**, czyli aplikacji AI do planowania w grupie, które publikują ceny i sprzedają rocznie, zdarzeniowo lub jednorazowo. Obrona ceną jest więc słaba; wartość musi wynikać z zakresu ([kill-the-idea.md](kill-the-idea.md)). Zdanie „większość kategorii jest darmowa" dotyczy tu tylko przeglądniętych 7 narzędzi (większość ma darmowy rdzeń), nie całej kategorii.

## Pricing Model

**Jednostka wartości: ekipa** (jedna ekipa to jedna płatność). Powód: ekipa to naturalna grupa użytkowników, a płatnik jest jeden. Alternatywy z szablonu odrzucone: per user (płaci jedna osoba za sześć), per usage (zbyt złożone), per API call (horror operacyjny).

**Cykl płatności:** miesięczny lub roczny; plan roczny 300 zł (dwa miesiące gratis, czyli 25 zł miesięcznie; to ok. 17% rabatu, a nie 20% z szablonu).

## Tier Structure

Poprzednia wersja obiecywała w Plusie funkcje, których nie ma w MVP (Plan B, `.ics`, przypomnienia, pogoda, rytuały, rozliczenia). **Oferta obejmuje tylko to, co istnieje.** Tabela rozdzielona na MVP i po MVP:

| | **Free** (0 zł) | **Plus** (30 zł za ekipę miesięcznie) |
|---|---|---|
| **W MVP** | | |
| Osoby w ekipie | do 12 | do 12 |
| Kalendarz, aktywności, głosowanie, deklaracje, ranking terminu | tak (bez limitu) | tak (bez limitu) |
| Historia aktywności | 60 dni | bez limitu |
| Copilot (Łowca, Strażnik) | 3 uruchomienia miesięcznie na ekipę (na próbę) | Łowca 12, Strażnik 30 miesięcznie |
| **Po MVP (nie wchodzi do oferty, dopóki nie istnieje)** | | |
| Plan B z pogodą, eksport `.ics`, przypomnienia e-mail, rytuały | nie | faza B |
| Rozliczenia „kto ile wydał", ZGRANI Wrapped | nie | faza C |

**Uczciwa ocena:** w MVP Plus daje głównie więcej uruchomień AI i nielimitowaną historię. To **cienka propozycja płatna**, a rdzeń jest darmowy. Dlatego gotowość zapłaty trzeba testować na konkretnej ofercie, a nie zakładać (patrz niżej).

- **Wersja próbna:** 30 dni Plusa bez karty; potem ekipa wraca do Free i nic nie jest kasowane.
- **Jeden płatnik na ekipę;** w ekipie widać „Plus od: <imię>".
- **Limit osób jest ten sam w Free i Plus (do 12):** cała ekipa musi wejść do aplikacji, żeby miała sens. Płaci się za AI i wygodę, nie za dostęp.

### Odchylenia od szablonu `monetization-strategy` (z uzasadnieniem)

| Szablon | ZGRANI | Uzasadnienie / stan |
|---|---|---|
| 3 tiery (Free / Starter / Pro) | 2 tiery (Free / Plus) | Jednostką jest ekipa, więc „Pro dla power userów" nie ma naturalnego odbiorcy; prostota ma wartość przy jednej osobie utrzymującej produkt. **Wątpliwość:** brak kotwicy cenowej. Opcjonalny trzeci tier dla osób prowadzących kilka ekip nie jest wyceniany (brak danych, że taka grupa istnieje) |
| Cena poniżej $10 miesięcznie (klasa „Impulse") → Checkout, **bez triala** | próba 30 dni | Odchylenie. Hipoteza uzasadnienia: ekipy spotykają się rzadziej niż co tydzień, więc 7 dni może minąć bez jednego pełnego cyklu „termin ustalony". Do weryfikacji w rozmowach; alternatywa zgodna z szablonem: bez triala, tylko Free z 3 uruchomieniami |
| Freemium z limitem ok. 10 działań miesięcznie | Free z 3 uruchomieniami Copilota | Rdzeń jest nielimitowany; limitowany jest tylko AI, który jest jedynym kosztem zmiennym |
| Minimum $9–10 miesięcznie (szablon, §8, uzasadnienie: opłata 2,9% + $0,30) | 30 zł ≈ **$7,50** | **Poniżej minimum z szablonu.** Przy opłacie z szablonu (2,07 zł, 6,9% ceny) marża pozostaje dodatnia ([zalozenia-kosztow.md](zalozenia-kosztow.md)), więc opłata nie jest problemem. Problemem jest support i RODO przy jednej osobie (Support Trap), których marża 22–28 zł nie kupuje, oraz fakt, że cena jest jednocześnie niska względem szablonu i wysoka względem aplikacji AI. Ta rozbieżność jest sygnałem, że model „miesięcznie za ekipę" nie pasuje do rynku |

## Conversion Strategy

**Golden Rule z procedury:** pokaż wartość przed paywallem. Free daje 3 uruchomienia Copilota, żeby ekipa zobaczyła, że działa.

| Model | Za | Przeciw |
|---|---|---|
| Trial 30 dni bez karty | wyższa konwersja | porzucenie po próbie, obsługa |
| Freemium (3 uruchomienia) | akwizycja, brak ryzyka dla ekipy | niska konwersja, jeśli Free wystarcza (a tu może wystarczać: rdzeń bez limitu) |

**Micro-moments upsellu:**
1. Wyczerpany limit Copilota na Free: „Odblokuj dla ekipy".
2. Funkcja zablokowana: wyłącznie te, które istnieją (w MVP: historia powyżej 60 dni).
3. Koniec 30-dniowej próby: lista funkcji, które ekipa traci.
4. Roczny rabat przy pierwszym miesiącu płatnym.

**Główna słabość mechanizmu:** rdzeń jest darmowy (do 12 osób), więc dla wielu ekip Free będzie wystarczające. Płatne jest tylko AI i dodatki, a to nie jest jeszcze udowodnione jako powód do płacenia.

### Jak mierzyć gotowość zapłaty (poprawione po przeglądzie)

Poprzedni plan miał dwa błędy: próba trwa 30 dni, a pilotaż 2 tygodnie, więc **żadna ekipa pilotażowa nie zobaczy końca próby**, a konwersji nie da się zmierzyć; i Plus obiecywał funkcje niezbudowane. Zamiast tego:

1. **Konkretna oferta z realną decyzją** na końcu pilotażu: organizator dostaje cenę, formę (pass za wydarzenie / sezon / miesięcznie / rocznie) i zakres istniejący w MVP, i zapisuje imiennie decyzję oraz kwotę.
2. **Przedpłata lub zamówienie wstępne** dopiero po rozstrzygnięciu spraw prawnych i podatkowych (ADR-009); wcześniej tylko deklaracja.
3. **Trzy warianty ceny** w rozmowach discovery i na landingu ([gtm-strategy.md](gtm-strategy.md), eksperymenty E1 i E3), z pytaniem otwartym o oczekiwaną kwotę **zanim** padnie 30 zł (kotwiczenie).
4. Sygnał „deklaracja" to **nie dowód**; dowodem jest dopiero zapłata.

## Alternatywa: model zdarzeniowy i sezonowy (z [kill-the-idea.md](kill-the-idea.md))

Zamiast miesięcznego abonamentu: **pass za wydarzenie** i/lub **pass za sezon**. Zaleta: niski próg decyzji i dopasowanie do tego, jak ekipy faktycznie się spotykają (nieregularnie). Wada: **opłata stała operatora płatności**. Przy założonej opłacie 1,5% + 1 zł (stawka z serwisu zewnętrznego, **niepotwierdzona**):

| Cena | Opłata | Udział opłaty |
|---|---|---|
| 5 zł | 1,08 zł | 21,5% |
| 10 zł | 1,15 zł | 11,5% |
| 20 zł | 1,30 zł | 6,5% |
| 30 zł | 1,45 zł | 4,8% |

Z procedury: ceny rzędu $1–5 miesięcznie są trudne, bo stała opłata zjada marżę. Pass poniżej ok. 10 zł nie ma sensu bez innego operatora lub bez łączenia płatności. Kwoty pass-ów **do ustalenia w rozmowach**; nie mamy danych, żeby je podać.

## Scenariusze marży (nie prognoza!)

Procedura zawiera przykładową projekcję 12 miesięcy MRR. **Nie przenosimy jej do ZGRANI**, bo nie mamy żadnych danych o konwersji ani zasięgu. Zamiast prognozy: ile zostaje przy N płacących ekipach (Haiku 5.5, faza B z 1 wyszukiwaniem, limity Plusa wyczerpane, 30 zł miesięcznie, przed kosztami stałymi ok. 85 zł i podatkiem). Źródło: `ekonomia.py`, założenia w [zalozenia-kosztow.md](zalozenia-kosztow.md).

| Płacące ekipy | Przychód | AI + opłaty płatnicze | Zostaje (przed kosztami stałymi i podatkiem) |
|---|---|---|---|
| 4 | 120 zł | 11 zł | 109 zł (koszty stałe 85 zł) |
| 10 | 300 zł | 26 zł | 274 zł |
| 50 | 1500 zł | 132 zł | 1368 zł |
| 120 | 3600 zł | 318 zł | 3282 zł |

**Zastrzeżenia (z przeglądu):** model nie jest wybrany. Przy Sonnet 5.5 i 2 wyszukiwaniach marża z ekipy spada do 22,31 zł, a próg opłacalności z komercyjną pogodą rośnie z 8 do 10 ekip. **Tabela pomija koszt AI ekip na planie Free** (do 0,60 zł miesięcznie na ekipę przy Sonnecie; dla 200 ekip Free to 120 zł miesięcznie). Wszystkie warianty: [zalozenia-kosztow.md](zalozenia-kosztow.md) §4–5.

Limit działalności nierejestrowanej w 2026 (10 813,50 zł przychodu na kwartał, według serwisów poradnikowych, do sprawdzenia) odpowiada ok. 120 płacącym ekipom przez cały kwartał. Szczegóły kosztów: [resource-analysis.md](resource-analysis.md).

## Payment Infrastructure (do ustalenia, ADR-009)

- **Operator płatności:** do wyboru. Procedura wspomina Stripe (Paddle przy VAT w UE). **Czy wybrany operator obsłuży osobę bez firmy, jaka jest opłata i jak wyglądają faktury i VAT: do sprawdzenia.** W pilotażu można przyjmować płatności ręcznie albo wcale.
- **Dokumenty:** regulamin, polityka prywatności, zwroty, prawo odstąpienia i zgoda na natychmiastowe rozpoczęcie usługi cyfrowej, reklamacje (do sprawdzenia z prawnikiem; to nie jest porada).
- **Dostęp do funkcji po płatności:** przez webhook operatora i tabelę subskrypcji.

## Go-Live Checklist (z szablonu, stan)

- [ ] Operator płatności (Stripe, Paddle przy VAT UE) wybrany i skonfigurowany (ADR-009)
- [ ] Strona z cennikiem: czytelna tabelka, bez „contact sales" (tabela powyżej to szkic)
- [ ] Regulamin i polityka prywatności (generator lub prawnik)
- [ ] Polityka zwrotów (szablon sugeruje 14 dni bez pytań; do uzgodnienia z przepisami konsumenckimi)
- [ ] E-mail powitalny po rejestracji (w MVP: potwierdzenie konta, patrz [mvp-scoping.md](mvp-scoping.md))
- [ ] Samoobsługowy upgrade z Free do Plus
- [ ] Ponawianie nieudanych płatności (operator zwykle robi to automatycznie; do sprawdzenia)

## Operacyjne Red Lines

- ❌ brak custom pricing i indywidualnych umów,
- ❌ brak rabatów powyżej 50%,
- ❌ brak planów ratalnych i faktur odroczonych,
- ❌ brak ceny poniżej poziomu, przy którym stała opłata zjada marżę,
- ✅ roczny rabat, samoobsługowy upgrade, jasna tabela cen, zwrot bez pytań w ustawowym terminie (do ustalenia).

## Proaktywne korekty (z procedury)

- 🚨 **Enterprise/B2B na starcie:** nie. Wariant D to hipoteza po rozmowach.
- 🚨 **Brak kotwicy cenowej:** jeden płatny tier, patrz wyżej.
- 🚨 **Cena niższa niż minimum z szablonu i wyższa od aplikacji AI naraz:** zmierzyć w rozmowach, zamiast bronić 30 zł z góry.

## [RISKS]

- **Brak gotowości zapłaty** przy rynku darmowych alternatyw.
- **Płatnik ≠ użytkownik:** jedna osoba płaci za sześć.
- **Rdzeń darmowy (do 12 osób):** możliwe, że Free wystarczy i konwersja będzie bliska zeru.
- **Cienki Plus w MVP:** płatna wartość to głównie więcej uruchomień AI.
- **Opłata stała operatora** niszczy marżę przy niskich kwotach pass-ów.
- **Prawo i podatki:** forma działalności, operator, konsument, VAT (nie jest to porada).
- **Ceny konkurentów** są z opisów w sklepach i mogą być nieaktualne lub różne w różnych krajach; niespójne źródła (Rallly, Doodle) oznaczone.

## Następny krok

Rozmowy discovery z pytaniem o formę i kwotę płatności (3 warianty), potem decyzja o modelu. **Kluczowe pytanie:** czy za 30 zł miesięcznie, 60 zł jednorazowo czy 12 zł za wydarzenie organizator zapłaci łatwiej?
