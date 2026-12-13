# ZGRANI — opis aplikacji (propozycja do walidacji w `saas-architect`)

**Autorka:** Laura Glina · **Przedmiot:** Tworzenie aplikacji internetowych 2026/2027 · **Wersja:** 5.1, 13.12.2026 (po stres-testach `kill-the-idea` wersji 4 i 5)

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

1. **Tablica pomysłów ekipy:** rolka z TikToka lub Instagrama trafia do ZGRANI przez „Udostępnij” na telefonie albo wklejenie linku, z jednym zdaniem notatki i oznaczeniem „dom” lub „wyjście”.
2. **Głosowanie** na pomysły z tablicy i propozycje asystenta.
3. **Termin:** każdy zaznacza, kiedy może, aplikacja wybiera najlepszy termin; jednym kliknięciem można dodać spotkanie do własnego kalendarza.
4. **Kto przychodzi** i prosty podział zadań (np. kto kupuje materiały do DIY).
5. **Przy wyjściach:** link do rezerwacji lub biletów u partnera.

Zaproszeni dołączają z linku, bez zakładania konta.

**Agent AI (wymóg projektu, uzasadniony w produkcie):** **Łowca pomysłów** to agent z pętlą narzędzi. Gdy ekipa nie może się zdecydować, proponuje 3 opcje dopasowane do liczby osób, budżetu i terminu. Źródła w MVP: rolki zapisane przez ekipę oraz ręcznie przygotowany katalog wydarzeń i ofert partnerów w Szczecinie (kilkadziesiąt pozycji uzupełnianych przez autorkę, bez wyszukiwania w internecie). Wyszukiwanie wydarzeń w internecie i prognoza pogody są poza MVP. Oferty partnerów są zawsze oznaczone „Partner” i nie wypychają lepiej pasujących pomysłów. Agent proponuje, ekipa decyduje. W concierge rolę agenta pełnię ręcznie (sama proponuję 3 opcje), żeby sprawdzić, czy propozycje w ogóle pomagają ekipie się zdecydować, zanim agent powstanie w kodzie.

**Poza MVP (po pilotażu):** pełna synchronizacja z kalendarzami, przypomnienia, zakup biletów bezpośrednio w aplikacji, stałe umowy z lokalnymi miejscami, Plan B przy złej pogodzie, wersja dla rodzin i par.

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
- **Platformy TikTok i Instagram:** treść rolek nie jest pobierana; zmiana ich zasad może utrudnić podgląd linków.
- **Prywatność i prawo:** dane uczestników i dostępności; sprzedaż biletów w aplikacji wymaga ustalenia formy działalności (dopiero po pilotażu).

## Następny krok

Akceptacja kierunku przez prowadzącego, rozmowy i concierge z sekcji 9, a potem przepisanie analizy w `plans/zgrani/` pod ten opis.

**Kluczowe pytanie:** czy ekipy, które dziś wysyłają sobie rolki do czatu, zaczną je zapisywać w ZGRANI, jeśli dzięki temu spotkania będą się częściej odbywać?
