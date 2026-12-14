# MVP Scope — ZGRANI

*Stan: 14.12.2026. Procedura: `mvp-scoping`. Godziny to **szacunek, niezmierzony**, w dwóch wariantach: praca bez asystenta AI oraz z asystentem AI (generowanie typowego kodu, interfejsu i testów). **Decyzja autorki (14.12.2026): plan „9 tygodni”, budowa w ok. 9 tygodni po ok. 18 h tygodniowo (ok. 159 h z pomocą AI).** Kod MVP powstaje dopiero po bramce z [opis-aplikacji.md](opis-aplikacji.md) (sekcja 9).*

## Target Metrics (co walidujemy)

- **Główna hipoteza:** ekipa przechodzi w ZGRANI od rolki do spotkania, które się odbywa.
- **Metryka sukcesu:** co najmniej 2 spotkania ustalone w ZGRANI na ekipę miesięcznie, z czego co najmniej 70% dochodzi do skutku.
- **Metryka przychodu (pomocnicza, po uruchomieniu MVP):** co najmniej 1 rezerwacja przez link partnera na ekipę w pierwszych 2 miesiącach. To inny, wyższy próg niż w bramce przed budową (tam: co najmniej 1 rezerwacja łącznie w concierge).
- **Metryki nowych funkcji:** odsetek pól kafelka poprawionych przez użytkownika, liczba pytań doprecyzowujących, trafność dat bez roku, odsetek wstępnych terminów zatwierdzonych, liczba błędnych/odrzuconych wpisów Zwiadowcy. Progi: **brak danych**, ustalić po pilotażu.

## Core Loop

Organizator zakłada ekipę i wybiera tryb zatwierdzania → rolka trafia z menu Udostępnij albo przez wklejenie linku → Łowca przygotowuje kafelek z konkretnymi polami i prosi o doprecyzowanie, jeśli nie jest pewny → ekipa głosuje i zaznacza dostępność → przy dacie ważności Łowca proponuje wstępny termin w kalendarzu ekipy → organizator albo większość zatwierdza termin → każdy sam wybiera „Dodaj do mojego kalendarza” (.ics) → przy wyjściu link do partnera → po spotkaniu ekipa wraca z kolejną rolką.

## Audyt funkcji: cztery pytania

| Funkcja | Bez niej nie ma wartości? | Ktoś zapłaci/wróci dzięki niej? | Da się ręcznie? | < 4 h? | Decyzja |
|---|---|---|---|---|---|
| Kafelek rolki: kategoria, typ, koszt, czas, liczba osób, potrzebne rzeczy, data ważności, archiwum i „Kończy się wkrótce” | tak | tak (powód powrotu) | częściowo | nie | **Tier 1** |
| Głosowanie | tak | — | tak (czat) | nie | **Tier 1** |
| Rozpakowywacz Łowcy: podpis oEmbed, gdy dostępny, i notatka; pytanie przy niepewności, edycja pól, daty bez roku do potwierdzenia | tak | tak (mniej ręcznego opisywania) | tak | nie | **Tier 1** |
| Dostępność, wstępny termin w kalendarzu ekipy, zatwierdzenie organizatora albo większości, potem .ics | tak | — | tak | nie | **Tier 1** |
| Udostępnianie: Android Web Share Target, Skrót iOS, wybór ekipy, „Moje pomysły”, wklejenie linku | tak (wklejenie linku jako fallback) | tak (mniej tarcia) | tak | nie | **Tier 1** |
| Dołączanie z linku bez konta | tak (bez tego ekipa nie dołączy) | — | nie | nie | **Tier 1** |
| Lista osób, potrzebnych rzeczy i „Podziel zakupy” | częściowo | — | tak | nie | **Tier 1** |
| Link partnera z oznaczeniem „Partner” | nie dla użytkownika, tak dla przychodu | tak (prowizja) | tak | nie | **Tier 1** |
| Łowca (agent): narzędzia do rolek ekipy, katalogu Zwiadowcy i dostępności | nie | możliwe | tak (concierge) | nie | **Tier 1**, wymóg projektu |
| Zwiadowca lite (agent): 1 publiczne źródło, uruchamiany przez autorkę przyciskiem raz w tygodniu, deduplikacja, usuwanie minionych, akceptacja wpisów | nie | pośrednio (lokalne propozycje) | częściowo | nie | **Tier 1**, drugi agent; automatyzacja i kolejne źródła w Tier 2 |
| Przypomnienia e-mail | nie | wspiera powrót | tak | nie | Tier 2 |
| Zwiadowca automatyczny (harmonogram), 2–3 źródła | nie | pośrednio | tak (przycisk) | nie | Tier 2 |
| Pełna synchronizacja kalendarza | nie | — | — | nie | Tier 3 |
| Zakup biletów w aplikacji | nie | tak | link wystarcza | nie | Tier 3 |
| Plan B (pogoda) | nie | — | tak | nie | Tier 3 |

## Tier 1 (Must-Have) z estymatą

Szacunki obejmują nowy zakres funkcji i podstawowe testy integracji. Są hipotezą planistyczną, nie wynikiem pomiaru; koszty poprawiania kodu wygenerowanego przez AI mogą zmniejszyć oszczędność.

| Obszar | Element | h bez AI | h z pomocą AI |
|---|---|---|---|
| Rdzeń | tablica i kafelek: kategorie, typ spotkania, koszt, czas, liczba osób, potrzebne rzeczy, data ważności, licznik, archiwum i sekcja „Kończy się wkrótce” | 24 | 16 |
| Rdzeń | głosowanie | 10 | 5 |
| Rdzeń | dostępność, wstępny wpis w kalendarzu ekipy, zatwierdzanie (organizator/większość) i .ics dopiero po zatwierdzeniu | 26 | 16 |
| Rdzeń | udostępnianie: Web Share Target, Skrót iOS, wybór jednej/wielu ekip, „Moje pomysły” i wklejenie linku | 20 | 14 |
| Rdzeń | dołączanie z linku bez konta | 10 | 6 |
| Rdzeń | lista osób, potrzebnych rzeczy i podział zakupów | 12 | 7 |
| Rdzeń | link partnera z oznaczeniem i zliczaniem kliknięć | 6 | 3 |
| AI | Rozpakowywacz: podpis oEmbed, gdy dostępny, i notatka; wynik strukturalny, jedno pytanie przy niepewności, edycja pól, data bez roku do potwierdzenia | 18 | 12 |
| AI | Łowca: agent z pętlą narzędzi do rolek, katalogu wydarzeń i dostępności; 3 propozycje; oznaczenie partnera | 30 | 20 |
| AI / dane | Zwiadowca lite: 1 źródło publiczne, uruchamianie przyciskiem przez autorkę, odczyt zgodny z zasadami źródła, deduplikacja, usuwanie minionych pozycji, panel akceptacji | 16 | 10 |
| Podstawa | konto organizatora (logowanie linkiem e-mail) | 12 | 4 |
| Podstawa | interfejs mobile-first dla kafelka, skrzynki i zatwierdzeń | 38 | 20 |
| Podstawa | testy jednostkowe, E2E i urządzeń (daty, uprawnienia, share, .ics, katalog) | 22 | 11 |
| Podstawa | bezpieczeństwo i prywatność (RODO, polityka, zgody, usuwanie danych, uprawnienia ekipy) | 18 | 10 |
| Podstawa | wdrożenie, logi i obsługa błędów Zwiadowcy | 8 | 4 |
| Podstawa | e-maile systemowe | 4 | 1 |
| | **Razem (bez bufora)** | **274** | **159** |

**Wybrany plan „9 tygodni” (decyzja autorki, 14.12.2026):** 159 h z pomocą AI, czyli ok. **9 tygodni po ok. 18 h** (8 tygodni: ok. 20 h). Z buforem 20%: 190,8 h, co mieści się w limicie 200 h procedury. Bez asystenta AI: 274 h (z buforem 25%: 342,5 h, powyżej limitu). Harmonogram tydzień po tygodniu: [resource-analysis.md](resource-analysis.md).

Ten plan zachowuje wszystko, co wyróżnia ZGRANI (kafelek z konkretami, Rozpakowywacz, wstępny termin z zatwierdzeniem, Udostępnij, dwóch agentów), a odchudza tylko najdroższy element: Zwiadowca startuje z 1 źródłem i jest uruchamiany przyciskiem przez autorkę zamiast automatycznie z 2–3 źródeł (oszczędność ok. 19 h).

**Odrzucone warianty:**
- **„5 tygodni” (ok. 95 h):** odkładał Rozpakowywacz, Udostępnij i Zwiadowcę, czyli cofał produkt do wersji 5.1 z jednym agentem.
- **„Pełny zakres” (ok. 178 h, ok. 9–10 tygodni):** pełny Zwiadowca automatyczny z 2–3 źródłami już w MVP; przy tym samym czasie autorki bez zapasu, a automatyzacja może poczekać do sprawdzenia jakości 1 źródła.

**Jeśli budowa się opóźni**, w tej kolejności wypadają: „Podziel zakupy” (zostaje lista rzeczy), Skrót iOS (zostaje wklejenie linku), wybór wielu ekip naraz, licznik i archiwum (zostaje sama data ważności).

**Udział rdzenia (definicja jawna):** do rdzenia zaliczono kafelek, głosowanie, terminarz i zatwierdzanie, wprowadzanie rolek, listę osób/rzeczy, link partnera oraz pracę Łowcy, Rozpakowywacza i Zwiadowcy (katalog jest źródłem propozycji do spotkań). To 109 h (69%) wariantu z AI. W wariancie bez AI jest to 172 h (63%). Wskaźnik zależy od klasyfikacji funkcji, ale nie zalicza interfejsu ani podstawy technicznej do rdzenia.

## Tier 2 (pierwsza aktualizacja)

Przypomnienia e-mail dla osób, które nie zaznaczyły dostępności; historia spotkań ekipy; ulubione pomysły.

## What's Intentionally Cut

Zakup biletów w aplikacji i płatności, stałe umowy z lokalnymi partnerami, dwustronna synchronizacja kalendarzy, Plan B i prognoza pogody, wersje dla rodzin i par, aplikacja natywna, bot na Instagramie, wyszukiwanie po hashtagach i Business Discovery, rozpoznawanie zdjęć plakatów oraz ZGRANI Wrapped. Pobieranie lub oglądanie filmu z rolki: **nie robimy**; Rozpakowywacz używa wyłącznie notatki i podpisu dostępnego przez oficjalne oEmbed, jeśli jest dostępne.

**Świadome wykluczenia źródeł i metod:**
- Czytanie grup na Facebooku — brak dostępu i ryzyko naruszenia regulaminu.
- Przeglądanie TikToka przez agenta — Research API jest przeznaczone dla niekomercyjnych badaczy; scraping naruszałby regulamin.
- Czytanie prywatnych czatów WhatsApp/Messenger — brak dostępu i brak zgody na ingerencję w prywatną komunikację.
- Pobieranie zapisanych kolekcji z TikToka/Instagrama — brak API. Jednorazowy import archiwum danych jest tylko możliwością do sprawdzenia, nie funkcją MVP.

Zwiadowca ogranicza się do danych publicznych i źródeł, których warunki pozwalają na taki odczyt. Konkretne źródła, metoda pobierania i uprawnienia: **do sprawdzenia przed wdrożeniem**; nie zakładamy scrapingu.

## Tech Stack

Next.js + TypeScript, Supabase (PostgreSQL i logowanie), Vercel, API Claude (Haiku 5.5; cennik do sprawdzenia), funkcje udostępniania; szczegóły oraz niepewności: [tech-stack-audit.md](tech-stack-audit.md).

## Red Lines (czego nie wolno ciąć)

- Logowanie i bezpieczeństwo danych ekip.
- **Działająca płatność:** szablon wymaga jej w MVP. Odstępstwo: ZGRANI nie pobiera płatności od użytkowników, a przychód idzie przez link partnera. Do potwierdzenia z prowadzącym.
- Wysyłka wartości do użytkownika: termin w kalendarzu (.ics) to „Data Output” tego MVP.
- Hosting do ok. $20 miesięcznie: w pilotażu plany darmowe (do sprawdzenia warunki użycia komercyjnego).

## Checklist gotowości

- [ ] Bramka przed budową spełniona (concierge + partner + co najmniej 1 zmierzona rezerwacja)
- [x] Core loop opisany w jednym zdaniu
- [x] Tier 1 mieści się w limicie po doliczeniu bufora (159 h z AI; 190,8 h z buforem)
- [x] Decyzja autorki: plan „9 tygodni” (ok. 18 h tygodniowo)
- [ ] Lista cięć na wypadek opóźnień zatwierdzona
- [ ] Polityka prywatności i zgoda na AI

## Monitorowanie po starcie

Spotkania ustalone na ekipę tygodniowo, odsetek spotkań, które się odbyły, rolki dodane na ekipę, odsetek ekip wracających po 7 dniach, kliknięcia w linki partnerów i rezerwacje.

## [RISKS]

- Wariant „z pomocą AI” zakłada, że kod generowany przez AI działa po niewielkich poprawkach; błędy w takim kodzie mogą zjeść oszczędność czasu.
- Plan „9 tygodni” to 159 h z pomocą AI (ok. 9 tygodni po 18 h); szacunki są niezmierzone.
- Dwa procesy AI, pobieranie z publicznych źródeł i panel akceptacji zwiększają koszt, złożoność i ryzyko utrzymania.
- OEmbed, Web Share Target, Skrót iOS i warunki źródła wydarzeń wymagają testu na docelowych urządzeniach i w aktualnej dokumentacji.
- Daty bez roku, duplikaty i błędne ekstrakcje mogą wymagać ręcznej korekty; próg akceptowalnej jakości: brak danych.
- Koszt wyszukiwania Zwiadowcy: założenie 3 zapytania na uruchomienie, 1 uruchomienie tygodniowo; dodatkowy koszt przetwarzania tekstu przez model: brak danych.
- Zwiadowca uruchamiany ręcznie zależy od regularności autorki; jeśli się sprawdzi, automatyzacja w Tier 2.

## Następny krok

[user-journey-map.md](user-journey-map.md) i [tech-stack-audit.md](tech-stack-audit.md).

**Kluczowe pytanie:** czy po pierwszych 4 tygodniach budowy tempo pozwala utrzymać 9-tygodniowy plan, czy trzeba sięgnąć po listę cięć?
