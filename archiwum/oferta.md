# ZGRANI — Aneks A: wersja komercyjna „ZGRANI Plus"

**Wersja 1 · 28.11.2026 · aneks do `docs/koncepcja.md` (wersja 2)**
Autor: Claude, dla Laury Gliny. Liczby w §5 pochodzą ze skryptu `scripts/ekonomia.py`.
Wymagania wykładowcy (repozytorium `architekt-biznesu-saas-main`) są w `docs/kryteria.md`.

## 0. Zadanie dla agenta weryfikującego

1. Przeczytaj `docs/kryteria.md` (§1–§3), potem §1 tego aneksu (zakres) i sprawdź, czy aneks nie zmienia MVP z koncepcji v2 poza dwiema małymi rzeczami opisanymi w §1.
2. Sprawdź §2 (Copilot) względem zasad z §5.1 koncepcji: agent proponuje, człowiek decyduje; `groupId` i `userId` z sesji; adresy wpisuje kod. Szukaj miejsc, w których tryb rozmowy te zasady osłabia.
3. Sprawdź, czy liczby w §5 zgadzają się z wynikiem `python3 scripts/ekonomia.py`.
4. Sprawdź, czy każde twierdzenie prawne i podatkowe w §6 jest oznaczone jako „do sprawdzenia", a nie podane jako pewnik.
5. Nie zakładaj, że ceny w §3 i §5 są aktualne w dniu czytania. Zweryfikowano je 28.11.2026 (lista w §9).

Jeśli brakuje w repozytorium `docs/koncepcja.md` albo `scripts/ekonomia.py`, napisz o tym i nie zgaduj.

## 1. Zakres: co ten aneks zmienia, a czego nie

- **Zaliczenie jest pierwsze.** MVP z koncepcji v2 (pięć funkcji: konto i ekipa, aktywności ze slotami i deklaracjami, kalendarz, Łowca pomysłów, Strażnik terminów) zostaje bez zmian. Wymagania prowadzącego z Fazy 0 mają pierwszeństwo przed tym aneksem. Według repozytorium wykładowcy monetyzacja to **plan cenowy i rachunek kosztów**, a nie realny przychód (`docs/kryteria.md` §1). Dlatego §3 i §5 tego aneksu są częścią analizy do oddania. **Uwaga (29.11.2026):** procedura `mvp-scoping` ma Red Line „Działająca płatność", więc stwierdzenie „płatności w kodzie dopiero po zaliczeniu" jest za mocne. Zapis w `plans/zgrani/mvp-scoping.md`: płatność w **trybie testowym** w MVP, prawdziwe pobieranie opłat po decyzjach prawnych (ADR-009). Czy płatność ma działać na zaliczenie, rozstrzyga prowadzący.
- **Dwie małe zmiany w MVP** (razem ok. pół dnia pracy):
  1. Trzy elementy AI występują dla użytkownika jako jeden **Copilot ZGRANI**: jeden przycisk i trzy „chipy" (Co robimy? / Kiedy? / Jak?) zamiast trzech osobnych modułów. To zmiana nazwy i układu ekranu, a nie architektury.
  2. Przycisk **„Wklej do czatu"**: gotowy tekst z linkiem, który ekipa wkleja tam, gdzie i tak rozmawia. To hipoteza: zakładamy, że ekipy rozmawiają w komunikatorze, i sprawdzamy to w pilotażu.
- **Reszta to wersja komercyjna** (fazy B i C w §4). Nic z faz B i C nie powstaje, zanim MVP przejdzie pilotaż z progami sukcesu z §9 koncepcji. Dodatkowe funkcje nie sprawią, że ktoś zapłaci, jeśli podstawowa pętla (ekipa ustala termin w aplikacji w 24 godziny) nie działa.

## 2. Copilot ZGRANI

**Jak rozumiem „wewnętrzny copilot".** To asystent AI wbudowany w aplikację. Działa na kluczu API aplikacji po stronie serwera. Użytkownicy nie zakładają żadnych kont w narzędziach AI, nie widzą tokenów ani cen. Koszt jest po naszej stronie i wynosi grosze (§5). To nie jest GitHub Copilot z VS Code, który służy do pisania kodu i nie jest częścią produktu.

### 2.1 Co widzi użytkownik

- Faza A (MVP): przycisk „Zapytaj Copilota" w ekipie i trzy chipy: **Co robimy?** (Łowca), **Kiedy?** (Strażnik), **Jak?** (Plan B). Wynik zawsze jest szkicem z przerywanym obrysem, który zatwierdza człowiek.
- Faza B: dodatkowo pole tekstowe, np. „Zaproponuj coś na sobotę, 5 osób, do 40 zł na głowę, bez alkoholu", „Kto jeszcze nie odpowiedział?", „Co robiliśmy w październiku?". Odpowiedź nadal jest szkicem albo odczytem, nigdy akcją.

### 2.2 Jak działa technicznie

- Jeden silnik `runAgent()` z koncepcji (pętla narzędzi z limitem kroków). Trzy zestawy narzędzi to trzy tryby. W fazie B tryb rozmowy wybiera zestaw na podstawie pytania.
- Narzędzia są tylko odczytowe albo tworzą szkice: `search_ideas`, `fetch_oembed(linkId)`, `get_group_summary()` (agregaty i pseudonimy `Pn`), `rank_slots(activityId)`, `get_weather(slotId)`, `draft_activity`, `draft_reminder`.
- **Brak narzędzi, które wysyłają wiadomości, płacą, usuwają albo zmieniają ustawienia.** `groupId` i `userId` zawsze z sesji.
- Pytanie użytkownika w trybie rozmowy ma limit 500 znaków i jest traktowane jak dane, nie jak instrukcja systemowa.

### 2.3 Model i koszt (ADR-007)

- Domyślnie **Haiku 5.5** ($0,10 wejście / $0,50 wyjście za milion tokenów dla promptów do 100 tys. tokenów). Jeśli testy jakości z Fazy 0 (min. 20 zestawów testowych dla Łowcy) wypadną słabo, przechodzimy na **Sonnet 5.5** ($2 / $10).
- Różnica kosztu między modelami to ok. 4,6 zł na ekipę miesięcznie przy wyczerpanych limitach. O wyborze decyduje więc jakość odpowiedzi, a nie cena.
- Haiku 5.5 liczy **wszystkie** tokeny po wyższej stawce ($0,50 / $2,50), gdy prompt przekracza 100 tys. tokenów. Nasze prompty mają ok. 15 tys., ale reguła na przyszłość: nie wkładamy do promptu całej historii ekipy, tylko agregaty (limit 30 tys. tokenów w teście).
- Dokumentacja wyszukiwarki mówi o obsłudze „wszystkich modeli", ale nie wymienia Haiku 5.5. Przed wyborem sprawdzamy `capabilities.server_tools.web_search.supported` w Models API. Filtrowanie dynamiczne (`web_search_20260209`) nie jest nam potrzebne i nie obejmuje ZDR.

### 2.4 Nowe ryzyko prywatności: tekst wpisany przez użytkownika

W koncepcji v2 Strażnik nie dostaje żadnego tekstu wpisanego przez użytkowników. Pole tekstowe w fazie B tę zasadę **świadomie łamie**: pytanie użytkownika trafia do modelu i może zawierać imiona innych osób.

- Decyzja ADR-008: wprowadzamy tryb rozmowy dopiero po zmianie polityki prywatności i regulaminu oraz po dodaniu ostrzeżenia przy polu („nie wpisuj danych wrażliwych ani nazwisk").
- Zostaje filtr imion na wyjściu (z §5.1 koncepcji) i zgoda dwupoziomowa (`groups.ai_enabled`, `users.ai_included`).
- Pseudonimizacja nie jest anonimizacją. To zdanie zostaje w polityce prywatności.

## 3. Oferta i cennik

| | **Free** (0 zł) | **Plus** (30 zł / ekipa / miesiąc) |
|---|---|---|
| Osoby w ekipie | do 12 | do 12 |
| Kalendarz, aktywności, głosowanie, deklaracje | tak | tak |
| Historia aktywności | 60 dni | bez limitu |
| Copilot | 3 uruchomienia miesięcznie na ekipę (na próbę) | Łowca 12, Plan B 12, Strażnik 30 miesięcznie |
| Eksport `.ics`, przypomnienia e-mail, rytuały, pogoda | nie | tak (faza B) |
| Rozliczenia „kto ile wydał", ZGRANI Wrapped | nie | tak (faza C) |

- **Wersja próbna:** 30 dni Plusa bez karty. Po okresie próbnym ekipa wraca do Free, nic nie jest kasowane.
- **Plan roczny:** 300 zł (dwa miesiące gratis), czyli 25 zł miesięcznie.
- **Limit osób jest ten sam w Free i Plus.** Nie ograniczamy liczby osób w Free, bo cała ekipa musi wejść do aplikacji, żeby miała sens. Płaci się za AI i wygodę, a nie za dostęp.
- **Jeden płatnik na ekipę.** W ekipie widać „Plus od: <imię>". Pozostali nie płacą nic.
- **Cena na osobę:** 6 osób to 5,00 zł, 4 osoby to 7,50 zł, 12 osób to 2,50 zł miesięcznie.
- **Jednostka wartości:** ekipa (jedna ekipa to jedna subskrypcja), a nie osoba.
- **Dwa plany zamiast trzech.** Prostota jest celowa: zasada z repozytorium wykładowcy mówi, że prosty model cenowy bije skomplikowany. Szablon monetyzacji (§7 pliku `monetization-strategy.md`) opisuje jednak tiery Free/Starter/Pro. Przed oddaniem trzeba sprawdzić ten szablon i albo dopisać uzasadnienie dwóch planów, albo dodać trzeci (np. Pro dla większych społeczności; tego planu nie wyceniałem).
- **Mechanizm konwersji (propozycja do pilotażu):** (1) po wyczerpaniu 3 uruchomień Copilota w miesiącu aplikacja pokazuje ofertę Plusa; (2) koniec 30 dni próby pokazuje listę funkcji, które ekipa traci; (3) płaci osoba, która założyła ekipę, albo ta, która kliknie „Odblokuj dla ekipy".

### 3.1 Konkurencja (sprawdzone 28.11.2026, tylko narzędzia do wyboru terminu)

> **Zaktualizowane 29.11.2026.** Pełniejszy przegląd (7 konkurentów, w tym aplikacje z AI obejmujące też „co robimy": Howbout, Partiful, Cobble, TRIPTI.ai, NextMove) jest w `plans/zgrani/competitor-audit.md`. Pytanie zadane niżej („czy istnieją aplikacje obejmujące też »co robimy«") ma odpowiedź: **tak**. Wniosek o pozycjonowaniu samym zakresem trzeba więc przeformułować, a cena 30 zł jest wyższa od punktów odniesienia aplikacji z AI (patrz `monetization-strategy.md`). Tabela niżej obejmuje tylko narzędzia do wyboru terminu.

| Narzędzie | Co daje za darmo | Płatny plan |
|---|---|---|
| Doodle | wg Rallly: jedna ankieta do 10 terminów i reklamy; blog Doodle opisuje ten plan jako „nieograniczone ankiety" (źródła się różnią) | ok. $7 miesięcznie za osobę przy płatności rocznej (GetApp); inne źródło podaje $15 miesięcznie |
| Rallly | podstawowe ankiety, przechowywanie 30 dni, bez reklam | ok. $6 miesięcznie za miejsce, $84 rocznie |
| When2meet | bez konta i bez limitu | brak |

**Wniosek, który trzeba powiedzieć wprost:** 30 zł (ok. $7,50 przy założonym kursie 4 zł za dolara) to mniej więcej cena **jednego** płatnego miejsca w tych narzędziach. ZGRANI nie wygra ceną. Wygrywa zakresem: ustala nie tylko kiedy, ale też co, kto przyjdzie i jak, a do tego pamięć ekipy i Copilot. Czy istnieją aplikacje obejmujące też „co robimy" (nie tylko „kiedy"): sprawdzone 29.11.2026, istnieją (patrz uwaga wyżej).

## 4. Funkcje w fazach

Skala nakładu: S = do 1 dnia, M = 2–5 dni, L = tydzień lub więcej (dla początkującej osoby z agentami AI; to oszacowanie, nie obietnica).

### Faza A: w MVP (małe)

| # | Funkcja | Po co | Nakład | Uwagi |
|---|---|---|---|---|
| 1 | Copilot jako jedno wejście (chipy) | prostszy ekran, jedna „marka" AI | S | tylko UI |
| 2 | „Wklej do czatu" | zaproszenie i wynik głosowania tam, gdzie ekipa rozmawia | S | link z podglądem; hipoteza do pilotażu |

### Faza B: Plus v1 (po pilotażu)

| # | Funkcja | Po co | Nakład | Ryzyko i koszt |
|---|---|---|---|---|
| 3 | Copilot z polem tekstowym | główny wyróżnik oferty | M | ADR-008 (§2.4), więcej wstrzyknięć w prompt |
| 4 | Eksport `.ics` i prywatny link subskrypcji kalendarza | termin ekipy ląduje w kalendarzu telefonu | S–M | token 128 bitów, możliwość unieważnienia |
| 5 | Przypomnienia e-mail (Strażnik) | mniej „kto zapomniał odpowiedzieć" | M | koszt wysyłki u dostawcy do sprawdzenia; wiadomości transakcyjne, bez marketingu |
| 6 | Pogoda i Plan B na deszcz | „pada, więc zamiast ogniska planszówki" | M | licencja pogody, patrz niżej |
| 7 | Rytuały (powtarzalne aktywności) | „co pierwszy piątek miesiąca" otwiera szkic głosowania, organizator zatwierdza | M | retencja |
| 8 | Motyw ekipy (nazwa, kolor, emoji) | przywiązanie do ekipy | S | kosmetyka |

**Pogoda i licencja.** Darmowe API Open-Meteo jest tylko do użytku niekomercyjnego, z atrybucją CC-BY i limitem 10 tys. zapytań dziennie. Na zaliczenie (bez przychodu) to wystarcza. Gdy aplikacja pobiera opłaty, potrzebna jest licencja komercyjna. Dostawca ogłosił plan Standard za $29 miesięcznie (1 mln zapytań), ale jego strona z cennikiem nie podaje kwot, więc kwotę trzeba potwierdzić mailem. Dlatego pogodę włączamy dopiero przy min. 8 płacących ekipach (§5) albo wybieramy tańszego dostawcę (ADR-010).

### Faza C: po pierwszych płacących ekipach

| # | Funkcja | Po co | Nakład | Ryzyko i koszt |
|---|---|---|---|---|
| 9 | Rozliczenia „kto ile wydał" | typowy ból ekipy; mocny powód do płacenia | M | **tylko liczenie**, bez przyjmowania i przekazywania pieniędzy; granicę z usługą płatniczą potwierdzić z prawnikiem |
| 10 | ZGRANI Wrapped (podsumowanie ekipy co kwartał) | kanał wzrostu: ekipa udostępnia kartę | M | statystyki liczy kod, model pisze tekst z pseudonimami |
| 11 | Link dla gościa bez konta | mniejsze tarcie przy dołączaniu | M–L | nowy model tożsamości, przegląd bezpieczeństwa |
| 12 | Miejsce spotkania „po drodze" | wygoda | L | licencje map i geokodowania, koszt |

### Odłożone albo odrzucone

- **Zdjęcia i album ekipy:** koszt przechowywania, moderacja treści, wizerunek, RODO, możliwa obecność osób niepełnoletnich.
- **Odczyt Google Calendar przez OAuth:** wymaga weryfikacji aplikacji przez Google (do sprawdzenia). Zamiast tego jest eksport `.ics`.
- **Powiadomienia przez WhatsApp:** płatne wiadomości.
- **Przyjmowanie lub przekazywanie pieniędzy między członkami ekipy.**
- **Automatyczne zbieranie z TikToka i Instagrama:** bez zmian, patrz bramki B2 w koncepcji.

## 5. Ekonomia (zastępuje tabelę „Koszty" z §9 koncepcji)

**Korekta.** Tabela w koncepcji v2 liczyła koszt według przykładowych cen Sonneta 4.x ($3 / $15). Aktualne ceny są niższe, więc ta tabela traci ważność. Zweryfikowane ceny (28.11.2026): Haiku 5.5 $0,10 / $0,50, Sonnet 5.5 $2 / $10 za milion tokenów, wyszukiwanie w sieci $10 za 1000 wyszukiwań.

**Założenia** (do podmiany na prawdziwe): kurs 4,0 zł za dolara; hosting 80 zł miesięcznie; domena 5 zł miesięcznie; opłata płatnicza 1,5% + 1 zł (stawka z serwisu zewnętrznego, do potwierdzenia na stronie operatora); użycie Plusa: Łowca 12, Plan B 12, Strażnik 30 uruchomień miesięcznie, prompt Łowcy ok. 15 tys. tokenów.

> **Uwaga 30.11.2026 (po przeglądzie planu).** Tabela poniżej to koszt **pełnej wersji z fazą B** (z Planem B i wyszukiwaniem w sieci). W samym MVP, bez Planu B i bez wyszukiwania, koszt AI na ekipę Plus to 0,14 zł (Haiku) do 2,88 zł (Sonnet). Próg opłacalności z pogodą zależy od modelu: 8 ekip (Haiku) do 10 (Sonnet, 2 wyszukiwania). Koszt ekip na planie Free nie jest uwzględniony poniżej. Aktualny skrypt i pełne założenia: `plans/zgrani/ekonomia.py` i `plans/zgrani/zalozenia-kosztow.md`.

| Wariant | Koszt AI na ekipę miesięcznie (limity wyczerpane) |
|---|---|
| Haiku 5.5, 1 wyszukiwanie w Łowcy | 1,20 zł |
| Haiku 5.5, 2 wyszukiwania w Łowcy | 1,68 zł |
| Sonnet 5.5, 1 wyszukiwanie w Łowcy | 5,76 zł |
| Sonnet 5.5, 2 wyszukiwania w Łowcy | 6,24 zł |

- **Marża z jednej ekipy** (Haiku, 1 wyszukiwanie): 30,00 − 1,20 (AI) − 1,45 (płatność) = **27,35 zł**.
- **Próg opłacalności:** koszty stałe 85 zł → **4 płacące ekipy**. Z komercyjną pogodą ($29 ≈ 116 zł) koszty stałe to 201 zł → **8 płacących ekip**.
- **Skala (Haiku, limity wyczerpane, przed kosztami stałymi i podatkiem):** 10 ekip daje 274 zł, 50 ekip daje 1368 zł, 120 ekip daje 3282 zł miesięcznie.
- **Czego brakuje względem `resource-analysis.md`:** mamy koszty miesięczne i próg opłacalności. Brakuje kosztów jednorazowych (np. domena za rok, ewentualna rejestracja znaku) i runway (§8 tej procedury): ile miesięcy sfinansujesz z własnych pieniędzy, zanim ekipy zaczną płacić. Trzeba to uzupełnić po ustaleniu własnego budżetu; nie zgaduję tych kwot.
- **Limity użycia na Plus:** Łowca 12, Plan B 12, Strażnik 30 miesięcznie na ekipę, plus limity dzienne i globalne z §5.1 koncepcji. Twardy limit wydatków w Console ustawiamy na trzykrotność kosztu AI przewidywanego dla bieżącej liczby ekip (minimum $25) i alert przy 50% i 80%.
- **Limit działalności nierejestrowanej w 2026:** 10 813,50 zł przychodu należnego na kwartał (225% płacy minimalnej 4806 zł), co przy 30 zł daje ok. 120 płacących ekip przez cały kwartał. Po przekroczeniu zostaje 7 dni na wpis do CEIDG.

## 6. Pieniądze i prawo (do sprawdzenia, to nie jest porada)

Nie jestem prawnikiem ani doradcą podatkowym. Poniższe punkty to lista rzeczy do zbadania **przed pierwszą złotówką**.

1. **Prawa do projektu.** Projekt powstaje na zaliczenie. Sprawdź regulamin uczelni i wymagania prowadzącego: kto ma prawa do pracy i czy komercjalizacja jest dozwolona.
2. **Forma działalności.** Nierejestrowana czy jednoosobowa firma. Zwykle są dodatkowe warunki (np. wcześniejsza działalność w ostatnich 60 miesiącach; to z pamięci, do sprawdzenia). Księgowy albo biznes.gov.pl.
3. **Płatności.** Czy wybrany operator obsłuży osobę bez firmy; jaka jest opłata; faktury i paragony; VAT. W pilotażu można przyjmować płatności ręcznie albo wcale.
4. **Konsument.** Regulamin, polityka prywatności, prawo odstąpienia i zgoda na natychmiastowe rozpoczęcie usługi cyfrowej, reklamacje.
5. **RODO.** Zostaniesz administratorem danych osób z ekip. Potrzebne umowy powierzenia z dostawcami (hosting, API AI, e-mail) i procedura zgłaszania naruszeń. Wiek zgody na przetwarzanie danych to w Polsce 16 lat (do sprawdzenia), a ekipy mogą mieć nastolatków. Proponuję w regulaminie 16+ dla użytkowników i 18+ dla płatnika.
6. **Nazwa „ZGRANI".** Sprawdź kolizje znaku towarowego (UPRP, EUIPO) przed kampanią.
7. **Licencje dostawców:** pogoda (§4), TikTok i Instagram (bramki B2).

## 7. Ryzyka komercyjne

| # | Ryzyko | Co robimy |
|---|---|---|
| 1 | Nikt nie zapłaci, bo darmowe narzędzia wystarczają | W pilotażu dodać pytanie o gotowość zapłaty (min. 2 z 4 ekip deklaruje). To sygnał, nie dowód |
| 2 | Płaci jedna osoba, a korzysta sześć | Plus przypisany do ekipy z widocznym płatnikiem; rozliczenia w fazie C |
| 3 | Za dużo funkcji przed zaliczeniem | Bramka z §1: fazy B i C dopiero po pilotażu |
| 4 | Skok kosztu AI przez nadużycie | Limity na Plusie, limity globalne, twardy limit w Console |
| 5 | Haiku 5.5 daje słabe wyniki | ADR-007: przejście na Sonneta 5.5 kosztuje ok. 4,6 zł na ekipę miesięcznie |
| 6 | Uzależnienie od jednego dostawcy AI | Model jako konfiguracja za `runAgent()` |
| 7 | Utrzymanie po zaliczeniu (awarie, incydent RODO) w pojedynkę | Mało ekip na start, strona statusu, procedura z §6 |
| 8 | Cena zbliżona do konkurencji | Pozycjonowanie zakresem, nie ceną (§3.1) |

## 8. Decyzje do podjęcia

- **ADR-007:** model domyślny (Haiku 5.5 czy Sonnet 5.5), po testach jakości z Fazy 0.
- **ADR-008:** tryb rozmowy a prywatność (§2.4).
- **ADR-009:** operator płatności i forma działalności (§6).
- **ADR-010:** dostawca pogody (§4).
- **ADR-003 (do ponownego rozważenia):** porównać Better Auth z logowaniem Supabase. Repozytorium wykładowcy zaleca stack Starter (Next.js, Vercel, Supabase) i dopuszcza zmianę tylko z uzasadnieniem (czas do MVP 4–8 tygodni, koszt). Nie sprawdzałem aktualnych warunków Supabase.
- **Cena:** 30 zł jako punkt wyjścia. W pilotażu można pokazać trzem ekipom 30 zł, a czwartej inną kwotę, ale przy czterech ekipach to tylko wskazówka.

## 9. Źródła (sprawdzone 28.11.2026)

- Ceny Claude Haiku 5.5: https://pricepertoken.com/pricing-page/model/anthropic-claude-haiku-5.5 oraz https://mixed-news.com/en/?p=35955
- Ceny Sonnet 5.5 ($2 / $10): https://mixed-news.com/en/?p=35958
- Wyszukiwanie w sieci (cena, `max_uses`, obsługa modeli): https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
- Open-Meteo, warunki: https://open-meteo.com/en/terms oraz https://open-meteo.com/en/pricing
- Open-Meteo, plan komercyjny: https://openmeteo.substack.com/p/api-subscriptions-for-commercial
- Doodle i alternatywy: https://rallly.co/blog/is-doodle-still-free (źródło stronnicze, to konkurent), https://dupple.com/learn/best-doodle-alternatives, https://doodle.com/en/free-scheduling-tools-2026/, https://www.getapp.com/customer-management-software/a/doodle, https://www.usecarly.com/blog/tags/scheduling-poll/
- Opłaty płatnicze w Polsce (źródło zewnętrzne, do potwierdzenia): https://oliverpos.com/en-sg/payments/poland/
- Limit działalności nierejestrowanej 2026: https://poradnikprzedsiebiorcy.pl/-czym-jest-dzialalnosc-nierejestrowana-co-mowi-o-niej-ustawa oraz https://direct.money.pl/artykuly/porady/dzialalnosc-nierejestrowana-2026-limit-10-813,50-zl,-po-przekroczeniu-7-dni-na-ceidg
