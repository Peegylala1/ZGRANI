# ZGRANI — opis aplikacji (propozycja do walidacji w `saas-architect`)

**Autorka:** Laura Glina · **Przedmiot:** Tworzenie aplikacji internetowych 2026/2027 · **Wersja:** 6.1, 14.12.2026 (rozszerzony zakres MVP; nadal do walidacji)

## 1. Jednym zdaniem

ZGRANI pomaga ekipie przejść od „wysłałam Ci rolkę, fajne!” do **spotkania, które naprawdę się odbywa**: w domu (DIY, przepis, planszówki) albo na wyjściu (farma dyń, jarmark, kino, restauracja), z ustalonym terminem i listą osób, a przy wyjściach z biletami od partnerów.

## 2. Jeden główny rezultat, dwa rodzaje spotkań

**Rezultat, który mierzymy:** spotkanie ustalone w ZGRANI i zrealizowane (pomysł → decyzja → termin → kto przychodzi).

| | Spotkania w domu | Wyjścia i wypady |
|---|---|---|
| Przykłady | DIY z TikToka, gotowanie z przepisu z rolki, wieczór planszówek | farma dyń, jarmark, kino, restauracja, atrakcje w okolicy |
| Rola w produkcie | **częste użycie:** ekipa wraca do aplikacji co tydzień lub dwa | **przychód:** bilety i rezerwacje u partnerów |
| Czy zarabiamy | **nie**, w pełni darmowe | **tak**, prowizja od biletów i rezerwacji |

Spotkania domowe nie muszą zarabiać. Ich zadaniem jest nawyk: ekipa, która co tydzień planuje w ZGRANI wieczór w domu, ma aplikację pod ręką, gdy wybiera płatne wyjście. Wyjścia bez spotkań domowych byłyby rzadkie (kilka razy w miesiącu), więc ludzie zapominaliby o aplikacji między nimi.

**To hipoteza, nie fakt:** że ekipy planujące w ZGRANI spotkania domowe użyją go także przy płatnych wyjściach. Sprawdzamy ją w concierge (sekcja 9) przed budową; jeśli się nie potwierdzi, spotkania domowe zostają jako darmowa część produktu, a model zarobku trzeba przemyśleć.

## 3. Dla kogo

**Pilotaż i walidacja:** stałe ekipy znajomych (ok. 20–35 lat) z jednego miasta (wstępnie Szczecin), które spotykają się co najmniej raz w miesiącu i wysyłają sobie rolki z pomysłami.

**Wizja (kolejne etapy, po pilotażu):** rodziny planujące wspólne aktywności i wypady oraz pary szukające pomysłów na wspólny czas. Mechanika aplikacji jest ta sama, ale komunikację i kanał dla nich przygotujemy dopiero po sprawdzeniu pomysłu na ekipach znajomych.

## 4. Problem (hipoteza do sprawdzenia w rozmowach)

- Pomysły z rolek giną w czacie po kilku dniach.
- Spotkanie odkłada się, bo nikt nie chce zdecydować, co robić i kiedy.
- Przy wyjściach jedna osoba szuka biletów, kupuje za wszystkich i zbiera pieniądze.

## 5. Rozwiązanie (MVP)

1. **Dodawanie rolki:** wklejenie linku wszędzie; na Androidzie „Udostępnij → Więcej → ZGRANI” przez Web Share Target zainstalowanej aplikacji webowej; na iPhonie gotowy Skrót iOS „Dodaj do ZGRANI” w menu Udostępnij. Jeśli link ma trafić do jednej ekipy, dodajemy go od razu; przy kilku pojawia się wybór „Do której ekipy?” (ostatnio używane na górze, można wybrać kilka). Bez decyzji trafia do prywatnej skrzynki „Moje pomysły”.
2. **Kafelek rolki:** tablica pokazuje kategorię (DIY, gotowanie, planszówki, kino, koncert, jarmark, natura, sport), typ (dom / wyjście / wypad za miasto), koszt na osobę, czas, liczbę osób, potrzebne rzeczy i datę ważności albo „bez terminu”. Przy potrzebnych rzeczach jest „Podziel zakupy” do przypisania, kto co przynosi. Daty mają licznik, np. „zostało X dni”; wygasłe pozycje przechodzą do archiwum, a „Kończy się wkrótce” jest na górze tablicy.
3. **Głosowanie i planowanie:** ekipa głosuje na zapisane rolki lub propozycje Łowcy. Przy pomyśle z datą ważności Łowca sprawdza dostępność ekipy i proponuje najlepszy termin jako **wstępny wpis wyłącznie w kalendarzu ekipy w ZGRANI**.
4. **Zatwierdzenie i kalendarze prywatne:** przy tworzeniu ekipy wybiera się, czy termin zatwierdza organizator, czy większość. Dopiero po zatwierdzeniu każdy może osobno użyć „Dodaj do mojego kalendarza” (.ics). Nic nie jest automatycznie zapisywane do prywatnego kalendarza; eksport wymaga działania użytkownika.
5. **Uczestnicy i wyjścia:** zaproszeni dołączają z linku bez zakładania konta; ekipa widzi listę osób i podział potrzebnych rzeczy. Przy wyjściach dostępny jest link do rezerwacji lub biletów partnera.

### Dwóch agentów AI

- **Zwiadowca (wersja lite w MVP):** raz w tygodniu, uruchamiany przyciskiem przez autorkę, sprawdza 1 publiczne źródło wydarzeń w Szczecinie (np. kalendarz miejski albo stronę kina), zgodnie z jego zasadami. Buduje katalog wydarzeń z datą, miejscem, ceną i kategorią, usuwa duplikaty oraz minione pozycje. Nowe wpisy czekają na akceptację autorki przed publikacją. Korzysta wyłącznie z danych publicznych. Automatyczne uruchamianie i kolejne źródła (łącznie 2–3) dochodzą po MVP, jeśli jakość pierwszego źródła się sprawdzi. Konkretne źródło i dozwolony sposób odczytu: **do sprawdzenia przed wdrożeniem**.
- **Łowca:** agent z pętlą narzędzi do rolek ekipy, katalogu Zwiadowcy i dostępności. Proponuje 3 opcje dopasowane do grupy, wykorzystuje zapisane rolki i głosy, przypomina o kończących się wydarzeniach (np. „kończy się w niedzielę, w sobotę może 4 z 5”) i proponuje wstępny termin. Oferty partnerów są zawsze oznaczone „Partner”.
- **Rozpakowywacz rolek** jest częścią Łowcy: korzysta z notatki dodającej osoby oraz podpisu rolki pobranego przez oficjalne oEmbed, gdy jest dostępne. Nie ogląda filmu. Samo nadawanie kategorii/pól jest pojedynczym wywołaniem modelu ze strukturalnym wynikiem, nie osobnym agentem. Gdy model nie jest pewny, zadaje jedno pytanie zamiast zgadywać; pola można poprawić jednym kliknięciem. Daty bez roku są liczone względem dnia dodania i oznaczane „do potwierdzenia”.
- **Zasada:** agent proponuje, człowiek decyduje; Zwiadowca nie publikuje bez akceptacji autorki, Łowca nie zatwierdza spotkania za ekipę.

### Świadome wykluczenia

- Nie czytamy grup na Facebooku — brak dostępu i ryzyko naruszenia regulaminu.
- Agent nie przegląda TikToka: Research API jest przeznaczone dla niekomercyjnych badaczy; scraping naruszałby regulamin.
- Nie czytamy prywatnych czatów WhatsApp/Messenger.
- Nie pobieramy zapisanych kolekcji z TikToka/Instagrama (brak API); jednorazowy import pobranego archiwum danych jest możliwością **do sprawdzenia**, nie funkcją MVP.

### Po pilotażu (nie w MVP)

- Bot na Instagramie: udostępnienie rolki w DM do @zgrani i przekazanie jej na tablicę przez Instagram Messaging API (załącznik `ig_reel` z podpisem). Tylko rozmowy 1:1, bez czatów grupowych; wymaga informacji, że to automat. Odbiór rolek zgłaszano jako problematyczny — wykonalność **do przetestowania**.
- Zwiadowca na Instagramie: wyszukiwanie hashtagów (limit 30 unikalnych hashtagów na 7 dni na konto, App Review Meta, bez nazw autorów) oraz Business Discovery dla profili lokali partnerskich, np. nowych menu. Limity i dostępność wymagają sprawdzenia w aktualnej dokumentacji Meta.
- Zdjęcie plakatu lub screenshot → karta wydarzenia.
- ZGRANI Wrapped: roczne podsumowanie ekipy do udostępnienia na Instagramie jako możliwy kanał wzrostu.
- Automatyczny Zwiadowca z 2–3 źródłami (później codziennie), nowości od partnerów i podpowiedź ekipy przez agenta przy udostępnianiu.

## 6. Model biznesowy (hipoteza, niepotwierdzona)

- **Dla użytkowników aplikacja jest darmowa.** Spotkania domowe nie są monetyzowane.
- **Prowizja od biletów i rezerwacji przy wyjściach:** na start przez programy partnerskie platform biletowych lub kody rabatowe lokalnych miejsc; po pilotażu stała współpraca z kinami, restauracjami i jarmarkami oraz zakup biletów w aplikacji.
- **Stawki prowizji: brak danych.** Zanim powstanie kod, zadaniem jest zdobyć konkretne warunki od co najmniej jednego programu partnerskiego albo jednego lokalnego miejsca (patrz sekcja 9).
- **Obsługa zakupów:** płatność, zwroty i reklamacje obsługuje platforma biletowa lub partner; ZGRANI tylko przekierowuje, więc nie przyjmuje zgłoszeń dotyczących biletów.

## 7. Konkurencja (desk research, do weryfikacji testami)

Czaty i zapisane kolekcje w TikToku/Instagramie (pomysły bez decyzji i terminu), kalendarze grupowe i aplikacje do spotkań (np. Howbout, Partiful, Doodle: termin bez tablicy pomysłów z rolek), aplikacje z pomysłami od AI (np. Cobble, TRIPTI.ai: propozycje bez rolek ekipy i lokalnych partnerów), platformy biletowe (zakup przez jedną osobę, bez wspólnej decyzji).

**Przewaga ZGRANI:** ścieżka „rolka → pomysł → głosowanie → termin → (bilety)” w jednym miejscu, po polsku, dla spotkań domowych i wyjść, z lokalnymi partnerami i historią ekipy. Pojedyncze funkcje łatwo skopiować; przewagą mają się stać z czasem historia ekip i lokalna sieć partnerów.

## 8. Dotarcie (bez płatnych reklam)

Treści na TikToku i Instagramie z pomysłami na spotkania w domu i wypady w okolicę („zapisz dla ekipy w ZGRANI”); zaproszenia z linku przy każdym spotkaniu; po pilotażu partnerzy pokazujący ZGRANI swoim gościom. Jedno miasto na start.

## 9. Walidacja przed budową i kryteria decyzji

| Test | Czas | Kontynuujemy, jeśli… | Zmieniamy kierunek, jeśli… |
|---|---|---|---|
| 10 rozmów z organizatorami spotkań w ekipach | 2 tygodnie | co najmniej 5 osób wysyła sobie rolki z pomysłami i opisuje odkładanie spotkań jako częsty problem | mniej niż 3 osoby widzą ten problem |
| Concierge dla 3 ekip (tablica i termin prowadzone ręcznie) | 1 miesiąc | co najmniej 2 z 3 ekip same dodają rolki i ustalają w ten sposób co najmniej 2 spotkania w miesiącu | ekipy nie dodają rolek same albo wracają do czatu po pierwszym spotkaniu |
| Partner: 1 program partnerski lub 1 lokalne miejsce | równolegle | jest konkretna stawka prowizji albo kod rabatowy z mierzeniem rezerwacji | brak jakiegokolwiek partnera: wyjścia zostają w aplikacji bez prowizji, a model zarobku trzeba przemyśleć |
| Ścieżka do rezerwacji w concierge | w trakcie concierge | co najmniej 2 z 3 ekip wybierają w ten sposób także płatne wyjście, a link lub kod partnera daje co najmniej 1 mierzalną rezerwację | żadna ekipa nie przechodzi od pomysłu do rezerwacji przez ZGRANI |
| 10 treści na TikToku/Instagramie z listą oczekujących | 1 miesiąc | co najmniej 30 zapisów na listę | mniej niż 10 zapisów |

**Bramka przed budową (ustalona przed testami):** kod MVP powstaje dopiero wtedy, gdy spełnione są jednocześnie warunki z wierszy „Concierge”, „Partner” i „Ścieżka do rezerwacji” (czyli co najmniej 1 zmierzona rezerwacja przez link lub kod partnera; samo uzgodnienie warunków nie wystarcza). Jeśli nie, zmieniamy kierunek albo zakres, zanim napiszemy kod. Progi są propozycją do weryfikacji z prowadzącym.

## [RISKS]

- **Zmiana nawyku:** największe ryzyko. Ludzie mogą dalej wysyłać rolki do czatu; dlatego najpierw concierge, potem kod.
- **Przychód:** prowizje są niepotwierdzone i pojawią się dopiero przy wielu ekipach; przez pierwsze miesiące przychodu praktycznie nie będzie.
- **Dwie strony rynku:** partnerzy nie przyjdą bez użytkowników; start od programów partnerskich, które nie wymagają negocjacji.
- **Dotarcie:** zasięg treści w mediach społecznościowych jest niepewny.
- **Łatwość kopiowania:** przewaga z historii ekip i partnerów buduje się powoli.
- **Platformy i źródła:** dostępność oEmbed, Web Share Target, Skrótu iOS oraz publicznego źródła wydarzeń trzeba przetestować; warunki źródeł mogą się zmienić. Nie zakładamy scrapingu.
- **Jakość ekstrakcji:** podpis może nie zawierać wszystkich konkretów; błędna kategoria, koszt lub data może wymagać potwierdzenia przez użytkownika.
- **Zwiadowca:** źródło może zmienić format, ograniczyć automatyczny odczyt albo nie podawać cen; częstotliwość aktualizacji raz na tydzień może nie wystarczyć. Każdy nowy wpis wymaga akceptacji autorki.
- **Kalendarz:** brak automatycznego dostępu do prywatnych kalendarzy; reguła większości wymaga rozstrzygnięcia remisu i sposobu liczenia głosów (do ustalenia przed budową).
- **Prywatność i prawo:** linki, notatki, dostępność, głosy i dane grupy; zgodę na oEmbed i przetwarzanie przez model trzeba opisać. Sprzedaż biletów w aplikacji i działalność pozostają poza MVP.
- **Złożoność i czas:** MVP to ok. 159 h z pomocą AI (plan „9 tygodni” po ok. 18 h, decyzja autorki); szacunek niezmierzony, lista cięć na wypadek opóźnień w [mvp-scoping.md](mvp-scoping.md).

## Następny krok

Rozmowy i concierge z sekcji 9; budowa (plan „9 tygodni”, [mvp-scoping.md](mvp-scoping.md)) dopiero po spełnieniu bramki.

**Kluczowe pytanie:** czy ekipy zaczną zapisywać rolki i ustalać spotkania w ZGRANI na tyle regularnie, by uzasadnić pełne MVP z dwoma agentami?
