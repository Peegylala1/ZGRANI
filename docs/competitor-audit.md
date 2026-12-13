# Audyt konkurencji — ZGRANI

*Stan: 13.12.2026. Procedura: `competitor-audit` (skill `saas-architect`). Dotyczy opisu aplikacji w wersji 5.1 ([opis-aplikacji.md](opis-aplikacji.md)). Źródła: strony producentów, opisy w sklepach z aplikacjami i serwisy trzecie (lista na końcu). **Żadnej aplikacji nie testowano ręcznie**, więc pola wymagające obserwacji (czas do wartości, onboarding, wsparcie) mają wartość „brak danych”. Rynek polski nie był badany osobno.*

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

Położenie konkurentów wynika z opisów, nie z testów.

## Luki rynkowe (hipotezy)

1. **Rolki jako źródło pomysłów ekipy:** nikt z przejrzanych nie łączy zapisanych rolek z decyzją grupy.
2. **Spotkania w domu:** konkurenci z AI skupiają się na wyjściach na miasto; DIY, gotowanie i planszówki nie są obsługiwane.
3. **Polski rynek i lokalni partnerzy:** brak danych o polskich odpowiednikach; do sprawdzenia.

## MVP Scope (wniosek dla zakresu)

Z audytu wynika, że MVP musi wygrywać w jednym miejscu: **rolka → decyzja → termin**. Funkcje, które konkurenci robią lepiej (rozbudowany kalendarz Howbout, zaproszenia Partiful), w MVP mają być proste. Szczegóły: [mvp-scoping.md](mvp-scoping.md).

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

## Następny krok

[icp-persona.md](icp-persona.md): doprecyzować ekipę startową i przygotować rozmowy.

**Kluczowe pytanie:** co ekipa robi dziś z rolką, która jej się spodobała, i w którym momencie pomysł przepada?

## Źródła

- Profile 1–8: strony producentów i opisy w App Store wskazane w tabeli (adresy w kolumnie „Nazwa i adres”), stan 28.11.2026.
- Ceny Doodle i Rallly (sprzeczne między źródłami, niepotwierdzone na stronach cenników): https://rallly.co/blog/is-doodle-still-free (źródło stronnicze), https://dupple.com/learn/best-doodle-alternatives
- Partiful: https://help.partiful.com/hc/en-us/articles/27354376389403-Does-Partiful-cost-money, https://sacra.com/c/partiful
- Howbout: https://apps.apple.com/app/id1477248221, https://howbout.app/groups
- Ceny TRIPTI.ai i NextMove: opisy zakupów w App Store (adresy w tabeli), niepotwierdzone na stronach producentów.
- eBilet, współpraca dla partnerów: https://www.ebilet.pl/now/wspolpraca/
