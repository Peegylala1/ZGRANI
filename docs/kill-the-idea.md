# Kill the Idea (pre-mortem) — ZGRANI

*Stan: 14.12.2026. Procedura: `kill-the-idea`. Ocena nowego zakresu MVP w wersji 6 ([opis-aplikacji.md](opis-aplikacji.md)); wcześniejsze stres-testy dotyczyły mniejszego zakresu. Postawa procedury: projekt może upaść w ciągu 6 miesięcy, więc szukamy dowodów na porażkę.*

## Historia werdyktów

| Wersja opisu | Kierunek | Werdykt |
|---|---|---|
| 1–2 (28–30.11) | ekipy znajomych, abonament 30 zł za ekipę | PIVOT (jako biznes bliżej ABANDON) |
| 3 (02.12) | organizator wyjazdu z zaliczkami | PIVOT; odrzucona przez autorkę, bo zmieniała istotę pomysłu |
| 4 (03.12) | rolki → spotkanie, dom + wyjścia, prowizje | PIVOT |
| 5 i 5.1 (05–13.12) | jak 4 + jeden rezultat, zawężony pilotaż, mniejsze MVP, bramka przed budową | **PIVOT z warunkami** (opis poniżej) |
| 6 (14.12) | jak 5.1 + kafelki, Rozpakowywacz, zatwierdzanie terminów, share flow, Zwiadowca i drugi proces AI | **PIVOT z warunkami; ponowna walidacja zakresu** |
| 6.1 (14.12) | jak 6, Zwiadowca lite (1 źródło, przycisk); decyzja autorki: plan „9 tygodni” (159 h z AI) | bez zmiany werdyktu; usunięte ryzyko „zakres większy niż czas” |

## Pięć filtrów (wersja 6)

| Filtr | Ryzyko | Uzasadnienie |
|---|---|---|
| **Distribution Hell** | wysokie | TikTok/Instagram i share flow są kanałami/ścieżkami, ale nie dowodzą aktywacji; Wrapped jest dopiero po MVP i niepotwierdzony. Partnerzy jako kanał nadal są hipotezą. |
| **Feature, Not a Product** | średnio-wysokie | Kafelek z konkretnymi danymi, terminem i zatwierdzeniem jest pełniejszym przepływem, ale podobne elementy da się zastąpić czatem, kalendarzem i kolekcjami. Dwa agenty nie tworzą same z siebie przewagi. |
| **Support Trap** | wysokie | Dwa procesy AI, daty wymagające potwierdzenia, błędne/duplikujące się wpisy, moderacja źródeł i różne ścieżki share mogą wymagać ręcznej obsługi. Reklamacje biletów nadal obsługuje partner. |
| **Nice-to-Have** | wysokie | Ginące pomysły i odkładane spotkania to frustracja, nie strata pieniędzy; nie wiadomo, czy wystarczy, by zmienić nawyk. |
| **Zero-Moat** | wysokie | Funkcje i agenta łatwo skopiować; przewaga (historia ekip, lokalni partnerzy) buduje się powoli. |

## 🚩 Red Flags

1. **Dwa zachowania w jednym modelu:** darmowe spotkania domowe mają budować nawyk, a wyjścia dawać prowizję. Związek między nimi to hipoteza.
2. **Niepotwierdzona ekonomika:** stawki prowizji i konwersja do rezerwacji są nieznane.
3. **Krytyczne założenie adopcji:** ekipa musi zapisywać rolki w osobnym miejscu zamiast w czacie.
4. **Zakres a czas:** MVP to ok. 159 h z pomocą AI; autorka przyjęła plan „9 tygodni” po ok. 18 h. Szacunek niezmierzony; lista cięć na wypadek opóźnień w [mvp-scoping.md](mvp-scoping.md).
5. **Nowe źródło danych i dwa procesy AI:** legalny, stabilny odczyt źródła wydarzeń (w MVP 1), koszt tokenów Zwiadowcy i jakość danych pozostają do sprawdzenia.
6. **Walidacja mierzy zainteresowanie, a nie przychód**, dopóki concierge nie obejmie prawdziwych rezerwacji.

## ⚠️ Yellow Flags

1. Próba 3 ekip w concierge jest za mała, by przesądzać o popycie.
2. Progi testów są propozycją, nie benchmarkiem.
3. Zmiany zasad TikToka i Instagrama mogą utrudnić podgląd linków.
4. Wartość Rozpakowywacza, Łowcy i Zwiadowcy dla głównej hipotezy trzeba sprawdzić; concierge może symulować propozycje ręcznie.
5. Zatwierdzanie większością wymaga reguły remisu, a błędne daty, ceny i kategorie — korekty.

## 💀 Death Scenario (po 4 miesiącach)

Budowa przekracza plan 9 tygodni, a część integracji share albo źródeł wydarzeń wymaga zmian po testach. Zwiadowca dostarcza niekompletne lub zmienne dane i autorka spędza czas na moderowaniu; ekipy poprawiają większość kafelków albo nadal wysyłają rolki na czat. Łowca i Rozpakowywacz zwiększają koszt, ale nie podnoszą powrotów. Treści i zaproszenia przynoszą zapisy, nie rezerwacje; prowizje nie pokrywają kosztów utrzymania. Projekt zostaje wstrzymany przed ukończeniem pełnego MVP.

## 📉 Werdykt: **PIVOT z warunkami**

Problem pozostaje hipotezą, a wersja 6 dodaje funkcje, które mogą poprawić wygodę, ale istotnie zwiększają koszt i ryzyko wykonania. Nie zmieniamy podstawowego problemu ani modelu darmowego dla użytkowników/prowizji od partnerów, lecz nie należy budować pełnego zakresu bez walidacji popytu, źródeł danych i harmonogramu.

### Warunki przejścia na PROCEED WITH CAUTION

1. Concierge: co najmniej 2 z 3 ekip same dodają rolki i ustalają co najmniej 2 spotkania w miesiącu.
2. Partner: konkretne warunki prowizji z jednego programu partnerskiego albo kod rabatowy jednego lokalnego miejsca z mierzeniem rezerwacji.
3. Ścieżka do rezerwacji: co najmniej 1 zmierzona rezerwacja przez link lub kod partnera w czasie concierge (samo uzgodnienie warunków nie wystarcza).
4. Wykonalność techniczna: sprawdzone na urządzeniach docelowych share flow; potwierdzone publiczne źródło (w MVP 1) z dozwolonym sposobem odczytu. Jeśli nie, odpowiednią funkcję wyciąć lub zostawić ręczną obsługę.
5. Harmonogram: przyjęty plan „9 tygodni” (159 h z AI, decyzja autorki 14.12.2026); przegląd tempa po 3 tygodniach budowy.

Pełna tabela testów i bramka: [opis-aplikacji.md](opis-aplikacji.md), sekcja 9.

## Procedura wyjścia: co zostało zmienione, a czego świadomie nie zmieniamy

| Rada stres-testu | Decyzja | Uzasadnienie |
|---|---|---|
| Zawęzić odbiorcę | **przyjęte**: pilotaż tylko ekipy znajomych, jedno miasto (Szczecin) | rodziny i pary zostają w wizji |
| Ręczny test przed budową | **przyjęte**: concierge, bramka | — |
| Potwierdzić przychód przed budową | **przyjęte**: partner przed kodem | — |
| Wybrać tylko płatne wyjścia | **odrzucone** | spotkania domowe to istota pomysłu i źródło częstego użycia; ich związek z wyjściami sprawdzamy w concierge |
| Odłożyć agenta AI | **częściowo przyjęte** | Łowca pozostaje w MVP; Rozpakowywanie jest pojedynczym wywołaniem, a Zwiadowca osobnym procesem. Wartość i koszty obu trzeba rozdzielić w pomiarze |

**Bezpieczniejsza alternatywa (gdyby warunki nie zostały spełnione):** ZGRANI skupione na wyjściach grupowych z jednym lokalnym partnerem w Szczecinie (np. kino albo organizator jarmarku), z prowizją od każdej rezerwacji; spotkania domowe zostają jako darmowy dodatek. To ten sam problem z bardziej bezpośrednią drogą do przychodu.

## [RISKS]

- Największe niewiadome: zmiana nawyku ekip, przejście od darmowego użycia do rezerwacji, ekonomika prowizji.
- Nowe ryzyka: legalny dostęp do źródeł, koszt i jakość ekstrakcji, różnice Android/iOS oraz większy zakres względem czasu solo.
- Ocena nadal opiera się na opisie; nie ma jeszcze danych z użytkowników ani prototypu technicznego.

## Następny krok

Rozmowy i concierge ([icp-persona.md](icp-persona.md), [gtm-strategy.md](gtm-strategy.md)); po wynikach ponowny `kill-the-idea`.

**Kluczowe pytanie:** czy nowe automatyzacje zwiększą powroty i mierzalne rezerwacje na tyle, by uzasadnić dodatkowe ok. 83 h wobec poprzedniego MVP z pomocą AI?
