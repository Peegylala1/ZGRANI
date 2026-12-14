# Audyt konkurencji — ZGRANI

*Stan: 14.12.2026. Procedura: `competitor-audit` (skill `saas-architect`). Dotyczy proponowanego zakresu MVP w wersji 6 ([opis-aplikacji.md](opis-aplikacji.md)). Źródła konkurencji pozostają takie jak w poprzednim desk research; nie wykonano nowego przeglądu funkcji opisanych w v6. **Żadnej aplikacji nie testowano ręcznie**, więc pola wymagające obserwacji (czas do wartości, onboarding, wsparcie) mają wartość „brak danych”. Rynek polski nie był badany osobno.*

## Najważniejszy wniosek

Każdy element ZGRANI istnieje osobno: termin (Doodle, Rallly), kalendarz znajomych (Howbout), zaproszenia i bilety (Partiful), propozycje AI (Cobble, NextMove, TRIPTI.ai), zapisywanie pomysłów (kolekcje w TikToku i Instagramie). **W przejrzanych źródłach (9 pozycji, wyłącznie desk research) nie znaleźliśmy narzędzia, które łączy rolki zapisane przez ekipę z decyzją, terminem i biletami w jednym miejscu, po polsku.** To nie dowodzi, że takiego narzędzia nie ma na rynku; to hipoteza do sprawdzenia testami i badaniem polskiego rynku. Jeśli się potwierdzi, jest to szansa, ale też ostrzeżenie: połączenie funkcji łatwo skopiować, więc przewaga musi wynikać z nawyku ekip i lokalnych partnerów.

## Profile konkurentów

| # | Nazwa i adres | Co oferuje | Cena i model | Integracje | Kanał wzrostu (widoczny) | Słabości wobec ZGRANI |
|---|---|---|---|---|---|---|
| 1 | Doodle, https://doodle.com | ankiety terminów | plan darmowy; płatny ok. $7–15 miesięcznie za osobę (źródła się różnią) | brak danych | brak danych | tylko termin, bez pomysłów i osób |
| 2 | Rallly, https://rallly.co | ankiety terminów, open source | darmowy; Pro ok. $6 miesięcznie lub $84 rocznie (kwoty się nie składają, do weryfikacji) | brak danych | brak danych | tylko termin |
| 3 | Howbout, https://howbout.app | wspólny kalendarz znajomych, dostępność, plany | darmowy; Howbout+ (cena nieopublikowana w przejrzanych źródłach) | Google, Outlook, kalendarz telefonu (wg opisu) | TikTok (wg opisu w sklepie) | brak „co robimy” jako głównej funkcji; aplikacja mobilna |
| 4 | Partiful, https://partiful.com | zaproszenia, RSVP, gość bez aplikacji | rdzeń darmowy; dodatki, m.in. bilety | brak danych | udostępnianie linków (SMS, Instagram, WhatsApp) | nie wybiera terminu w grupie; nastawiony na imprezy |
| 5 | Cobble, https://apps.apple.com/us/app/cobble-ai-group-planner/id1472811526 | AI proponuje miejsca, ekipa głosuje bez aplikacji | darmowy (App Store) | brak danych | brak danych | głównie miejsca na mieście, bez spotkań domowych i terminów |
| 6 | TRIPTI.ai, https://apps.apple.com/app/id6759098014 | uzgadnianie terminu wyjazdu, głosowanie bez konta | darmowy + jednorazowe dodatki ($2,99–14,99) | brak danych | brak danych | skupienie na wyjazdach |
| 7 | NextMove, https://apps.apple.com/us/app/nextmove/id6784037525 | AI tworzy plan wyjścia z trasą | darmowy + Pro ok. $29,99 rocznie | brak danych | brak danych | brak wyboru terminu w grupie |
| 8 | Czat (WhatsApp, Messenger) + kolekcje w TikToku/Instagramie | wysyłanie rolek, ankiety w czacie, zapisane kolekcje | darmowe | wbudowane | wbudowane | pomysły giną, brak decyzji i terminu w jednym miejscu; **największy konkurent: nawyk** |
| 9 | Platformy biletowe (np. eBilet, https://www.ebilet.pl) | sprzedaż biletów na wydarzenia | prowizja i opłaty serwisowe | osadzanie sklepu i oznaczone linki dla partnerów (strona współpracy eBilet) | brak danych | kupuje jedna osoba, bez wspólnej decyzji; dla ZGRANI raczej **partner** niż konkurent |

**Pola szablonu bez obserwacji:** Time-to-value, Onboarding, Automation vs Manual, Support, Trust: **brak danych** dla wszystkich pozycji. Metoda uzupełnienia: test ręczny 3 aplikacji (Howbout, Cobble, Partiful), patrz checklista.

## Macierz pozycjonowania (szkic, bez pomiarów)

Osie: **zakres** (tylko termin → od pomysłu do spotkania) × **skąd pomysły** (żadne → AI ogólne → treści zapisane przez ekipę).

| | Bez pomysłów | Pomysły od AI | Pomysły z rolek ekipy |
|---|---|---|---|
| **Tylko termin** | Doodle, Rallly | — | — |
| **Termin + kto przychodzi** | Howbout, Partiful | TRIPTI.ai | — |
| **Od pomysłu do spotkania** | — | Cobble, NextMove | **ZGRANI (cel)** |

Położenie konkurentów wynika z opisów, nie z testów. Nowy zakres ZGRANI (kafelki z kosztami/datami, ekstrakcja podpisu, wstępny termin z zatwierdzeniem, Web Share Target/Skrót iOS i lokalny katalog) **nie został porównany w osobnym badaniu**; nie wnioskujemy, że konkurenci tych funkcji nie mają.

## Luki rynkowe (hipotezy)

1. **Rolki jako źródło pomysłów ekipy:** nikt z przejrzanych nie łączy zapisanych rolek z decyzją grupy.
2. **Spotkania w domu:** konkurenci z AI skupiają się na wyjściach na miasto; DIY, gotowanie i planszówki nie są obsługiwane.
3. **Polski rynek i lokalni partnerzy:** brak danych o polskich odpowiednikach; do sprawdzenia.
4. **Kafelki i terminy:** konkretne pola, daty kończące się i zatwierdzenie mogą ułatwiać organizację; brak danych, czy konkurenci mają podobny przepływ i czy ekipy go cenią.
5. **Lokalny katalog wydarzeń:** Zwiadowca może dostarczać propozycje ze Szczecina; stabilność źródeł, ich warunki i unikalność tej funkcji: do sprawdzenia.
6. **Udostępnianie z telefonu:** Android Web Share Target i Skrót iOS mogą ograniczyć tarcie, ale działanie i przewaga nad wklejeniem linku wymagają testu.

## MVP Scope (wniosek dla zakresu)

Z audytu wynika hipoteza, że MVP powinno wygrywać w jednym miejscu: **rolka → konkretne pola → decyzja → zatwierdzony termin**. Katalog Zwiadowcy i udostępnianie są dodatkowymi elementami do walidacji, nie potwierdzoną przewagą. Funkcje, które konkurenci robią lepiej (np. rozbudowany kalendarz, zaproszenia), w MVP mają być proste. Szczegóły i koszt pełnego zakresu: [mvp-scoping.md](mvp-scoping.md).

## Metrics to Track (do porównań z konkurencją)

- odsetek spotkań, które zaczynają się od rolki zapisanej w ZGRANI,
- czas od dodania pomysłu do ustalonego terminu,
- odsetek zaproszonych, którzy odpowiadają bez przypomnienia,
- odsetek ekip, które wracają do aplikacji w kolejnym tygodniu.

## Checklista audytu

- [x] Profile 9 konkurentów z adresami
- [x] Macierz pozycjonowania (szkic)
- [x] Luki rynkowe (hipotezy)
- [ ] Test ręczny Howbout, Cobble, Partiful (autorka) — uzupełnia pola „brak danych”
- [ ] Sprawdzenie polskich aplikacji do planowania spotkań
- [ ] Weryfikacja cen na stronach producentów

## [RISKS]

- **Nawyk czatu** jest silniejszy niż jakikolwiek konkurent; ZGRANI musi być szybsze niż wysłanie rolki do czatu.
- **Kopiowanie:** Howbout albo Partiful mogą dodać tablicę pomysłów w jednej aktualizacji.
- **Dane z drugiej ręki:** ceny i funkcje pochodzą z opisów, część jest sprzeczna.
- **Platformy społecznościowe** mogą rozbudować własne planowanie wydarzeń w czacie.
- Nowe funkcje v6 nie są zweryfikowaną luką konkurencyjną; brak świeżego testu produktów i rynku polskiego.
- Katalog wydarzeń może zależeć od źródeł, których warunki albo formaty zmienią się; dozwolone metody pobierania: do sprawdzenia.

## Następny krok

[icp-persona.md](icp-persona.md): doprecyzować ekipę startową i przygotować rozmowy.

**Kluczowe pytanie:** czy test ręczny konkurentów pokaże, że kafelek z konkretnymi danymi i zatwierdzanym terminem rozwiązuje problem, którego używane dziś narzędzia nie rozwiązują?

## Źródła

- Profile 1–8: strony producentów i opisy w App Store wskazane w tabeli (adresy w kolumnie „Nazwa i adres”), stan 28.11.2026.
- Ceny Doodle i Rallly (sprzeczne między źródłami, niepotwierdzone na stronach cenników): https://rallly.co/blog/is-doodle-still-free (źródło stronnicze), https://dupple.com/learn/best-doodle-alternatives
- Partiful: https://help.partiful.com/hc/en-us/articles/27354376389403-Does-Partiful-cost-money, https://sacra.com/c/partiful
- Howbout: https://apps.apple.com/app/id1477248221, https://howbout.app/groups
- Ceny TRIPTI.ai i NextMove: opisy zakupów w App Store (adresy w tabeli), niepotwierdzone na stronach producentów.
- eBilet, współpraca dla partnerów: https://www.ebilet.pl/now/wspolpraca/
