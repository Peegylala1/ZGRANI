# User Journey Map — ZGRANI

*Stan: 14.12.2026. Procedura: `user-journey-map`. Czasy to cele, nie pomiary. Ścieżka dotyczy organizatora; uczestnik ma skróconą ścieżkę (sekcja na końcu).*

## Success Metric (przed mapowaniem)

**Pierwsza wartość (Aha):** ekipa ma wybrany pomysł i ustalony termin w kalendarzu.
**Cel czasowy:** do 48 h od wysłania linku ekipie; po stronie organizatora pierwsza propozycja widoczna w ciągu 5 minut od wejścia na stronę.

Uwaga: wartość zależy od odpowiedzi innych osób, więc pełne Aha nie może nastąpić w minutę, jak w szablonie. Wczesne Aha dla samego organizatora: **tablica z pierwszą rolką i 3 propozycjami Łowcy** po kilku minutach.

## Mapa 7 punktów

| Etap | Cel czasowy | Co widzi i robi organizator | Ryzyko tarcia | Jak je zmniejszamy |
|---|---|---|---|---|
| 1. Landing | 0–30 s | hasło „Od rolki do spotkania”, przycisk „Załóż ekipę” | niejasne, czym różni się od czatu | krótki film z ekranami: rolka → głosowanie → termin |
| 2. Rejestracja | do 1 min | e-mail i link logowania (bez hasła) | porzucenie przy rejestracji | tylko e-mail; nazwa ekipy później |
| 3. Dodanie rolki | 1–3 min | Android: Udostępnij → Więcej → ZGRANI (PWA/Web Share Target); iPhone: Skrót „Dodaj do ZGRANI”; wszędzie można wkleić link. Przy wielu ekipach wybiera jedną lub kilka; pomysł może trafić do „Moje pomysły”. | share target lub Skrót nie działa na konkretnym urządzeniu; brak linku pod ręką | fallback: wklejenie linku; sprawdzić share flow na urządzeniach przed startem |
| 4. Rozpakowanie | 15–30 s (cel, niepomiar) | Rozpakowywacz czyta notatkę i podpis z oficjalnego oEmbed, jeśli dostępne; wypełnia kategorię, typ, koszt, czas, liczbę osób, potrzebne rzeczy i datę. Nie ogląda filmu. | podpis nie zawiera danych, błędna ekstrakcja lub data bez roku | zadaje jedno pytanie zamiast zgadywać; pole poprawia się jednym kliknięciem; datę bez roku oznacza „do potwierdzenia” |
| 5. Pierwsza wartość ⭐ | do 5 min od wejścia | widzi kafelek z konkretnymi polami, linkiem i notatką; może „Podzielić zakupy”; pozycje z krótkim terminem pokazują licznik i trafiają do „Kończy się wkrótce” | nieprawidłowe dane z podpisu; za dużo pól | użytkownik zatwierdza/poprawia dane; brak terminu oznacza „bez terminu”; przeterminowane pozycje są archiwizowane |
| 6. Wstępny termin i zatwierdzenie | 1–3 dni | gdy pomysł ma datę ważności, Łowca sprawdza dostępność i proponuje najlepszy termin; wpis pojawia się tylko jako wstępny w kalendarzu ekipy ZGRANI. Organizator albo większość zatwierdza go zgodnie z ustawieniem ekipy. | brak odpowiedzi, remis w głosowaniu, błędne wyliczenie dostępności | widoczny status i licznik odpowiedzi; reguła remisu do ustalenia; bez zatwierdzenia nie ma eksportu .ics |
| 7. Prywatny kalendarz / partner | po zatwierdzeniu | każdy sam wybiera „Dodaj do mojego kalendarza” (.ics); przy wyjściu jest link partnera oznaczony „Partner” | użytkownik może nie dodać .ics; brak oferty | żadnego automatycznego zapisu do kalendarza prywatnego; opcja ręcznego dodania terminu |

**Odstępstwo od szablonu:** użytkownik nie płaci za ZGRANI. Konwersją biznesową jest mierzalne przejście do rezerwacji u partnera; eksport .ics wymaga osobnego działania użytkownika.

## Ścieżka uczestnika (bez konta)

Link w czacie → karta rolki i jej pola → głosowanie / zaznaczenie dostępności → wstępny termin w kalendarzu ekipy → zatwierdzenie przez organizatora albo większość → uczestnik sam wybiera „Dodaj do kalendarza” (.ics). Cel do ustalenia po teście; dotychczasowe „poniżej 1 minuty” wymaga ponownego pomiaru dla dłuższej ścieżki.

## Ścieżka operacyjna Zwiadowcy (autorka)

Raz w tygodniu (w MVP autorka uruchamia go przyciskiem): sprawdza 1 publiczne źródło zgodnie z jego zasadami (po MVP 2–3 źródła, automatycznie) → porządkuje wydarzenie (data, miejsce, cena, kategoria) → usuwa duplikaty i wydarzenia minione → autorka przegląda kolejkę i akceptuje/odrzuca wpisy → dopiero zaakceptowane pozycje trafiają do katalogu Łowcy. Konkretne źródła i metoda dostępu: do sprawdzenia; bez scrapingu niezgodnego z warunkami.

## Summary Metrics (cele)

- Wejście → założona ekipa: > 30%
- Założona ekipa → link wysłany ekipie: > 70%
- Link wysłany → co najmniej połowa ekipy odpowiada w 48 h: > 60%
- Ustalone spotkanie → kolejne ustalone w ciągu 14 dni: > 40%
- Wstępny termin → zatwierdzony termin oraz odsetek korekt kafelka: mierzyć; próg sukcesu brak danych
- Wpisy Zwiadowcy zaakceptowane / odrzucone oraz odsetek duplikatów: mierzyć; próg sukcesu brak danych

Wszystkie wartości to propozycje, nie pomiary.

## Critical Checkpoints

- 🚩 Uczestnik musi zakładać konto: wyklucza ścieżkę bez konta.
- 🚩 Organizator nie wie, co wkleić: dlatego przykładowe pomysły.
- 🚩 Ekipa odpowiada w czacie zamiast w aplikacji: mierzymy w concierge.
- 🚩 Użytkownik ufa błędnemu kosztowi lub dacie: pola i daty bez roku wymagają potwierdzania.
- 🚩 Źródło Zwiadowcy zmienia format albo warunki: nowe wpisy nie mogą być publikowane bez akceptacji.

## Monitoring po starcie

Dziennie: wejścia → ekipy, ekipy → link wysłany, czas do pierwszego terminu. Tygodniowo: ekipy wracające, spotkania ustalone, kliknięcia w linki partnerów.

## [RISKS]

- Pełna wartość zależy od innych osób, więc ścieżka jest dłuższa niż w typowym SaaS.
- Web Share Target, Skrót iOS i oficjalne oEmbed wymagają sprawdzenia na urządzeniach i w aktualnych zasadach platform; wklejenie linku jest ścieżką awaryjną.
- Udostępnienie linku z rolki nie daje gwarancji, że podpis/oEmbed będzie dostępny; nie pobieramy ani nie analizujemy filmu.
- Automatyczne rozpakowanie i tygodniowy katalog mogą zwiększyć czas obsługi błędów; nieznany jest odsetek ręcznych korekt.
- Wstępny wpis w kalendarzu ekipy nie jest synchronizacją z prywatnymi kalendarzami; .ics wymaga zgody użytkownika.

## Następny krok

[monetization-strategy.md](monetization-strategy.md).

**Kluczowe pytanie:** czy dodanie rolki przez share flow i poprawiony kafelek rzeczywiście skrócą drogę do zatwierdzonego spotkania, mimo dodatkowego kroku zgody?
