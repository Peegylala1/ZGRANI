# MVP Scoping — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Godziny to **szacunek dla doświadczonego dewelopera, niezmierzony**. Dla osoby początkującej czas będzie wielokrotnie dłuższy; nie mamy pomiaru, więc nie podajemy mnożnika.*

**Produkt w jednym zdaniu:** ekipa ustala w jednym miejscu, co robi i kiedy, a Copilot AI podpowiada pomysły i pilnuje, żeby nikt nie zapomniał odpowiedzieć.

## MVP Scope: ZGRANI

### Target Metrics (co walidujemy?)

Pilotaż: 4 ekipy po 3–6 osób, 2 tygodnie, za zgodą uczestników. Progi są propozycją do uzgodnienia z prowadzącym.

- [ ] W co najmniej 3 z 4 ekip termin ustalony w aplikacji w ciągu 24 h od utworzenia aktywności, bez wiadomości w czacie na ten temat.
- [ ] Co najmniej 80% zaproszonych osób zaznacza dostępność bez przypomnienia od człowieka.
- [ ] Co najmniej połowa ocenionych szkiców Łowcy dostaje „Przydatne" (min. 20 ocen).
- [ ] Co najmniej 2 z 4 ekip deklaruje gotowość zapłaty (sygnał, nie dowód; patrz [monetization-strategy.md](monetization-strategy.md), jak to mierzyć).
- [ ] Time-to-first-value (rejestracja organizatora do pierwszej propozycji od Łowcy) poniżej 5 minut.
- Churn miesięczny poniżej 10%: **poza zasięgiem dwutygodniowego pilotażu**, do pomiaru dopiero po uruchomieniu.

### Core Loop (organizator)

1. Rejestracja (e-mail i hasło, potwierdzenie e-mailem) → ok. 1–2 min.
2. Utworzenie ekipy (link zaproszenia powstaje, ale **jeszcze go nie wysyłamy**) → ok. 1 min.
3. „Co robimy?": Łowca zwraca 3 propozycje (z katalogu lub z wklejonego linku) → 1–2 min. **To moment Aha A1** (patrz [user-journey-map.md](user-journey-map.md)).
4. Utworzenie aktywności z 3 terminami → ok. 2 min.
5. „Wklej do czatu": organizator wysyła ekipie zaproszenie z linkiem.
6. Ekipa odpowiada → do 24 h, **poza kontrolą organizatora**.
7. Ranking terminów (kod liczy, Strażnik tłumaczy), zatwierdzenie → ok. 1 min.

Kolejność jest taka sama jak w mapie ścieżki (najpierw A1, potem zaproszenia). Krok 6 jest wąskim gardłem całej pętli.

### Mapa funkcji i estymaty (Tier 1 = MVP)

Kolumna „Rdzeń" oznacza funkcje wprost realizujące Core JTBD i interfejs do nich. **To definicja robocza, sporna**: czy interfejs i Łowca są „rdzeniem", zależy od odczytania szablonu („core feature, nie infrastruktura"), więc niżej pokazujemy wyniki także bez interfejsu.

| Funkcja | Tier | Czas (h) | Rdzeń | Cut? | Alternatywa / hack |
|---|---|---|---|---|---|
| Konto, ekipa, zaproszenia (token, role) | 1 | 16 | | ❌ | gotowa biblioteka uwierzytelniania, nie własne hashowanie haseł |
| E-mail: potwierdzenie konta i reset hasła | 1 | 6 | | ❌ | jeden dostawca poczty; wymóg szablonu („Basic Email Confirmation"); **dodane po przeglądzie, szacunek** |
| Aktywności, terminy, deklaracje | 1 | 20 | ✔ | ❌ | |
| Kalendarz miesięczny + nakładka zgrania | 1 | 12 | ✔ | ❌ | najprostszy widok miesięczny |
| `rankSlots` + testy jednostkowe | 1 | 6 | ✔ | ❌ | zwykła funkcja, nie model |
| Strażnik terminów (przepływ, 1 wywołanie modelu) | 1 | 8 | ✔ | ❌ | fallback: tekst z kodu |
| Łowca: katalog domowy + link/oEmbed + pętla narzędzi | 1 | 24 | ✔ | ❌ | katalog ok. 30 aktywności pisany ręcznie |
| Copilot UI (chipy, szkice, etykiety AI) | 1 | 8 | ✔ | ❌ | |
| Limity, `agent_runs`, zgody AI | 1 | 10 | | ❌ | limity w zmiennych środowiskowych |
| Free/Plus + limity + płatność (Checkout) | 1 | 14 | | ❌ | płatność w trybie testowym do czasu ADR-009 |
| Prywatność, regulamin, strony 404/500 | 1 | 8 | | ❌ | gotowe szablony |
| Wdrożenie, CI, monitoring | 1 | 8 | | ❌ | hosting z darmowym planem |
| Bezpieczeństwo (IDOR, SSRF, CSRF, testy) | 1 | 14 | | ❌ | `requireMembership` w każdym endpoincie |
| UI z prototypu (ekrany MVP, tokeny, dostępność) | 1 | 32 | ✔ | ❌ | tylko ekrany potrzebne do S1–S3 |
| Testy Vitest i Playwright (S1–S3) | 1 | 14 | | ❌ | |
| **Suma Tier 1** | | **200** | **110** | | |
| Łowca: wyszukiwanie w sieci | 2 | 8 | | ✅ CUT | po sprawdzeniu obsługi przez Haiku 5.5 |
| Plan B + pogoda | 2 | 16 | | ✅ CUT | po pilotażu; licencja pogody komercyjnej |
| Eksport `.ics` | 2 | 8 | | ✅ CUT | po pilotażu |
| Przypomnienia e-mail (poza potwierdzeniem i resetem) | 2 | 12 | | ✅ CUT | w MVP tekst „Wklej do czatu" wysyła organizator |
| Rytuały (powtarzalne aktywności) | 2 | 12 | | ✅ CUT | po pilotażu |
| Głosowanie gościa bez konta | 2 (do rozważenia: Tier 1) | ok. 24–40 | | ✅ CUT (decyzja otwarta) | szacunek M–L z koncepcji; nowy model tożsamości |
| Copilot z polem tekstowym (ADR-008) | 3 | brak estymaty | | ✅ CUT | po zmianie polityki prywatności |
| Rozliczenia „kto ile wydał", ZGRANI Wrapped, motyw ekipy | 3 | brak estymaty | | ✅ CUT | faza C |
| Czat w aplikacji, push, integracja z Google Calendar | 3 | | | ✅ CUT | poza zakresem |

**Suma Tier 1: 200 h** (194 h z poprzedniej wersji plus 6 h na e-mail). Rdzeń według definicji roboczej: 110 h.

**Pytanie „<4 godziny?" z szablonu (§2, pyt. 2)** zastosowano na poziomie grup funkcji, a nie pojedynczych funkcji, i żadna grupa w tabeli nie mieści się w 4 h. To odchylenie od szablonu: przy implementacji każdą grupę trzeba rozbić na plasterki, a dla większych szukać gotowych rozwiązań (kolumna „Alternatywa / hack").

### Warianty zakresu pierwszego wydania (przeliczone po przeglądzie)

Poprzednia wersja pisała „rdzeń + Strażnik ≈ 110 h". To był błąd: 110 h to suma kolumny „Rdzeń", w której jest też Łowca (24 h) i Copilot UI (8 h). Poprawne warianty, każdy z interfejsem, testami, bezpieczeństwem, wdrożeniem, prywatnością i e-mailem (podstawa 98 h):

| Wariant | Co zawiera | Godziny | Z buforem 25% | Rdzeń z UI / bez UI | Tygodnie przy 10 / 15 h tyg. (bez bufora) |
|---|---|---|---|---|---|
| **W0** | rdzeń bez AI i bez płatności | 136 | 170 | 51% / 28% | 13,6 / 9,1 |
| **W1** | W0 + Strażnik + limity i zgody AI | 154 | 193 | 51% / 30% | 15,4 / 10,3 |
| **W2** | W1 + Łowca + Copilot UI | 186 | 233 | 59% / 42% | 18,6 / 12,4 |
| **W3** | W2 + Free/Plus i płatność (tryb testowy) | **200** | **250** | 55% / 39% | 20,0 / 13,3 |

Wnioski:
- **Bufor.** Szablon `mvp-scoping` wymaga „≤ 200 h" i nie wspomina bufora; szablon `resource-analysis` wymaga bufora 20–30%. Które z nich obowiązuje dla limitu 200 h, nie jest rozstrzygnięte, więc podajemy oba. **Z buforem mieszczą się W0 i W1; W2 i W3 nie.**
- **Udział rdzenia.** Żaden wariant nie osiąga 60% przy definicji bez interfejsu. Przy definicji z interfejsem najbliżej jest W2 (59%). Pełny W3 ma 55% (nie 57% jak w poprzedniej wersji; zmiana wynika z dodania e-maila). Rdzeń w sensie funkcji (bez UI) to 39–42%.
- **Koszt AI.** AI to 50 h (Strażnik 8, Łowca 24, Copilot UI 8, limity i zgody 10), czyli **ok. 37% ponad wariant bez AI (136 h)** i 25% całości (200 h). Poprzednie „40–50%" było błędem rachunkowym.
- **Co to znaczy dla autorki:** jeśli oddawana aplikacja musi mieć agenta (Łowca), potrzebny jest co najmniej W2 (186 h, z buforem 233 h). Jeśli wystarczy plan i prototyp, W1 mieści się w limitach z zapasem. **To pytanie do prowadzącego** (patrz niżej).

### Pytanie o cięcie funkcji (z procedury)

„Którą z tych funkcji będzie miał użytkownik, kiedy będzie rozważać opłacenie planu?" Odpowiedź (hipoteza): **ranking terminu liczony po stronie aplikacji i szkice pomysłów od Copilota**. Pozostałe funkcje Tier 1 są warunkiem technicznym (konto, bezpieczeństwo, wdrożenie), a nie powodem do płacenia. Wszystkie funkcje faz B i C nie wchodzą, dopóki pętla z kroków 1–7 nie działa w pilotażu.

### Pytanie 80/20

„Czy mogę dostarczyć 80% wartości, obcinając 80% złożoności?" Wariant W0 (136 h) to rdzeń bez AI i bez płatności; W1 (154 h) dokłada Strażnika. Łowca i Copilot dokładają 32 h (W2). **Decyzja o AI w pierwszym wydaniu to decyzja o dodatkowych ok. 37% czasu.** Kryterium kursu (agenci AI), jeśli obowiązuje, uzasadnia Łowcę, ale jest to wybór, nie konieczność biznesowa.

### Walidacja bez budowy (pytanie 4 z szablonu) i no-code

Zanim którakolwiek funkcja z Tier 1 powstanie w kodzie, da się ją przetestować ręcznie (faza „Manual Operation"):

| Funkcja | Wersja ręczna (concierge / no-code) | Co sprawdzamy |
|---|---|---|
| Ranking terminu | arkusz lub ankieta w komunikatorze; Ty liczysz wynik | czy ekipa w ogóle odpowiada w 24 h i czy chce wyniku w jednym miejscu |
| Łowca pomysłów | Ty wysyłasz ekipie 3 ręcznie wybrane propozycje | czy propozycje są „Przydatne" (próg 50%) |
| Strażnik | Ty piszesz jedno przypomnienie do milczących | czy przypomnienie podnosi odsetek odpowiedzi |
| Płatność | deklaracja imienna z kwotą i formą (pass / miesięcznie / rocznie); przedpłata dopiero po ADR-009 | czy ktoś w ogóle zadeklaruje |

To odpowiada eksperymentom E1–E3 w [gtm-strategy.md](gtm-strategy.md).

### Bramka przed budową (moja rekomendacja, nie wymóg)

`AGENTS.md` zabrania budowy, dopóki hipoteza problemu nie jest „jasno zdefiniowana"; formalnie jest zapisana ([icp-persona.md](icp-persona.md), [job-to-be-done.md](job-to-be-done.md)). Zasada „Data-Driven Skepticism" z tego samego pliku przemawia za czymś mocniejszym: **po min. 5 rozmowach discovery i jednym concierge, przed krokiem 4 w planie budowy** (czyli zanim powstanie coś ponad szkielet konta i ekipy). Poprzednia wersja zakładała rdzeń równolegle z rozmowami; ta rekomendacja to zmienia. Decyzja należy do autorki i zależy od terminu.

## Red Lines (czego nie wolno ciąć)

| # | Red line | Stan w ZGRANI |
|---|---|---|
| 1 | Działający core feature | zapewnione w Tier 1 |
| 2 | Walidacja danych (`zod`), brak crashy na śmieciowym wejściu | zapewnione (walidacja we wszystkich endpointach i wyjściu agentów) |
| 3 | Bezpieczeństwo: HTTPS, haszowane hasła, podstawowe RODO | zapewnione (14 h bezpieczeństwa, 8 h prywatności) |
| 4 | **Działająca płatność** (bez niej nie wiadomo, czy ktoś zapłaci) | ⚠️ **tylko w W3 i w trybie testowym.** Prawdziwe pobieranie opłat wymaga ustaleń z ADR-009 (forma działalności, operator, podatki). Czy płatność jest wymagana do zaliczenia, rozstrzyga prowadzący |
| 5 | Opłacalny hosting: poniżej 20 USD miesięcznie | ⚠️ założenie 80 zł = **$20,00** (równo na granicy, nie poniżej); z domeną 85 zł = $21,25 (powyżej). Do rozstrzygnięcia w ADR-006 ([zalozenia-kosztow.md](zalozenia-kosztow.md) §7) |

## Checklist gotowości

- [x] Całkowity estimate ≤ 200 godzin: **200 h (W3) bez bufora**, zero zapasu; z buforem 250 h ⚠️
- [ ] 60%+ czasu na core feature, nie infrastrukturę: **55% przy definicji z interfejsem, 39% bez niego** ⚠️
- [ ] Plan pozyskania 10–20 beta-testerów bez budżetu (częściowo: [gtm-strategy.md](gtm-strategy.md))
- [x] Produkt wyjaśnialny w 1 zdaniu
- [ ] Wiadomo, za co ludzie płacą i ile: **hipoteza**, brak danych ([monetization-strategy.md](monetization-strategy.md))
- [x] Plan B, jeśli hipoteza się nie potwierdzi: wariant B (sam rdzeń, darmowy) i model zdarzeniowy ([kill-the-idea.md](kill-the-idea.md))

## Monitorowanie po starcie

- **Time-to-First-Value:** poniżej 5 minut do pierwszej propozycji.
- **Churn:** % ekip rezygnujących miesięcznie.
- **Feature Requests:** 3 najczęściej proszone funkcje (w tym czy proszą o głosowanie bez konta).
- **Support Load:** czy produkt wspiera się sam (liczba spraw na ekipę).
- **Decyzja:** metryki dobre → Tier 2; słabe → pivot lub kill (`kill-the-idea`).

## Tech Stack (najprostsze opcje)

Next.js, TypeScript, PostgreSQL, uwierzytelnianie do rozstrzygnięcia (ADR-003), `@anthropic-ai/sdk` na serwerze, jeden dostawca poczty, hosting z planem darmowym. Szczegóły: [tech-stack-audit.md](tech-stack-audit.md).

## [RISKS]

- **Zakres:** pełne MVP (W3) to dokładnie limit 200 h bez bufora i 250 h z buforem; rdzeń to 39–55% zależnie od definicji.
- **Estymaty niezmierzone** i dla doświadczonego dewelopera; autorka jest początkująca.
- **Płatność** jest red line procedury, ale w kodzie zależy od decyzji prawnych.
- **Wymóg konta dla zaproszonych** może zabić krok 6 pętli (decyzja o głosowaniu gościa).
- **AI w pierwszej wersji** dokłada ok. 37% czasu bez dowodu, że to ono przekona użytkowników.
- **Estymata e-maila (6 h)** to szacunek dodany po przeglądzie; może być niższa, jeśli dostawca uwierzytelniania wysyła wiadomości sam.

## Następny krok

`resource-analysis` i [zalozenia-kosztow.md](zalozenia-kosztow.md) (zrobione). **Kluczowe pytanie:** czy oddawana aplikacja musi zawierać agenta AI (wtedy W2 lub W3, 186–200 h plus bufor), czy wystarczy wariant W1 (154 h) i plan? Od odpowiedzi prowadzącego zależy zakres.
