# Kryteria zadania ZGRANI

**Stan: 29.11.2026 · wersja robocza · Faza 0 niedomknięta**

**Skąd to wiadomo.** Repozytorium wykładowcy (`krzysztofsaja/architekt-biznesu-saas`) zostało tym razem przeczytane **bezpośrednio** (README, `AGENTS.md`, `SKILL.md`, `.github/copilot-instructions.md`, wszystkie 12 procedur z `references/` i przykładowe plany). Poprzednia wersja tego pliku opierała się na relacji agenta z VS Code, czyli z drugiej ręki; tamte ustalenia zostały zweryfikowane i poniżej są poprawione tam, gdzie się różniły.

**Uwaga o źródłach.** Tabela wymagań w `koncepcja.md` §2 i Definition of Done w `CLAUDE.md` (WCAG 2.2 AA, Lighthouse ≥ 95, pięć funkcji MVP, testy Playwright, wdrożenie ze stronami 404/500) to **nasze własne standardy jakości**, a nie wymagania prowadzącego.

## 1. Co jest zadaniem według repozytorium

README repozytorium mówi, że student tworzy **własny podkatalog `plans/<nazwa>/`** z kompletną analizą pomysłu SaaS, korzystając z procedur ze skilla `saas-architect`. Repozytorium jest **wyłącznie dokumentacyjne** (Markdown, bez kodu aplikacji).

**Kształt planu** (z przykładów: `plans/ZGZR` = LookApp, aplikacja do garderoby, `neuroathlete`, `smieciarka-app`):

- `README.md` jako indeks (autor, opis, spis treści, status),
- osobny plik Markdown na każdą procedurę, nazwy w kebab-case (`kill-the-idea.md`),
- w każdej analizie sekcja `[RISKS]` oraz propozycja następnej procedury i jedno kluczowe pytanie na końcu,
- język polski,
- **zakaz zmyślania danych rynkowych** („brak danych" plus sposób ich zdobycia).

**Poprawka względem poprzedniej wersji:** „garderoba" to nie `plans/garderoba`, tylko `plans/ZGZR`. Plan ZGRANI w tym kształcie jest gotowy w folderze `plans/zgrani/` (14 plików).

## 2. Czy aplikacja musi zarabiać? Czy płatność musi działać?

**Zarabiać: według repozytorium nie.** Procedura `monetization-strategy` wymaga planu cenowego (jednostka wartości, tiery, mechanizm konwersji), a `resource-analysis` rachunku kosztów i progu opłacalności.

**Uwaga, która zmienia wcześniejszą poradę.** W `mvp-scoping` płatność (Stripe Checkout) jest w Tier 1, a **Red Line nr 4 brzmi „Działająca płatność"**. Wcześniej doradzałem: „płatności w kodzie dopiero po zaliczeniu". Obie rzeczy da się pogodzić tak, jak zapisano w `plans/zgrani/mvp-scoping.md`: płatność w **trybie testowym** w MVP, a prawdziwe pobieranie opłat dopiero po decyzjach prawnych (ADR-009). To jednak kompromis, a nie rozstrzygnięcie. **Czy płatność ma działać na zaliczenie, wie tylko prowadzący.**

## 3. Procedury (12, w 4 fazach)

| Faza | Procedury | Stan w `plans/zgrani/` |
|---|---|---|
| Discovery | `idea-generation`, `ice-ranking`, `kill-the-idea` | ✅ gotowe |
| Market Fit | `competitor-audit`, `icp-persona`, `job-to-be-done` | ✅ gotowe (ICP i JTBD jako hipotezy, 0 rozmów) |
| Product Scope | `mvp-scoping`, `user-journey-map`, `monetization-strategy` | ✅ gotowe |
| Feasibility | `tech-stack-audit`, `resource-analysis`, `gtm-strategy` | ✅ gotowe |

Dodatkowo `README.md` i `opis-projektu.md` (opis źródłowy projektu).

**Obowiązkowe procedury:** repozytorium ich nie wypisuje. „Kompletna analiza" nie jest zdefiniowana. Przykład `ethical-code-generator` jest opisany jako niekompletny (brak konkurencji, ICP, MVP scoping i GTM), co **sugeruje**, że te rzeczy są oczekiwane. Zrobiliśmy wszystkie 12, więc ta niepewność nas nie dotyczy.

## 4. Czego nadal nie wiadomo (⚠️ do uzupełnienia)

1. ⚠️ **Termin oddania.**
2. ⚠️ **Forma oddania i obrony** (zdalnie, prezentacja, egzamin ustny?).
3. ⚠️ **Kryteria oceny i punktacja.**
4. ⚠️ **Jak oddać plan:** pull request, fork, własna kopia? Mechanizm nie został zweryfikowany (strona pull requestów była zablokowana dla narzędzia).
5. ⚠️ **Czy to dwa osobne zadania**, czy jedno: (A) analiza w `plans/` bez kodu, (B) Twoja własna deklaracja, że projekt zaliczeniowy to kompletna strona, użyteczna, estetyczna, bezpieczna i z agentami AI. Nie wiadomo, czy A i B są oceniane razem, osobno, czy A jest pomocą do B. Dopóki to nie jest jasne, **traktuj oba jako możliwie oceniane**.
6. ⚠️ **Czy wymagani są agenci AI i w jakiej formie** (to zapisałaś Ty; repozytorium wykładowcy o agentach AI w projekcie studenta nie mówi).

Kto to wie: tylko prowadzący albo materiały od niego (treść zadania, e-mail, ogłoszenie na platformie kursu). Wklej je do rozmowy, a uzupełnię ten plik.

## 5. Checklista: ZGRANI względem repozytorium

| Wymaganie | Stan | Gdzie |
|---|---|---|
| Podkatalog `plans/zgrani/` z `README.md` i spisem treści | ✅ | `plans/zgrani/README.md` |
| 12 procedur, każda w osobnym pliku | ✅ | `plans/zgrani/*.md` |
| `[RISKS]` i następny krok w każdej analizie | ✅ | sprawdzone skryptem (14 z 14 plików) |
| ICE: wzór (I×C×E)/10 i JSON w ustalonym formacie | ✅ | `ice-ranking.md` |
| Brak zmyślonych danych rynkowych | ✅ w intencji | liczby mają źródło, skrypt albo etykietę „hipoteza" / „brak danych"; **warto, żebyś sprawdziła źródła konkurencji** |
| Rozmowy discovery (ICE zakłada ok. 10) | ❌ **0 z 10** | skrypt w `icp-persona.md`; to największa luka |
| Hands-on test konkurentów | ❌ | `competitor-audit.md` to desk research |
| Estymata MVP ≤ 200 h, ≥ 60% na rdzeń | ⚠️ 200 h (pełny wariant) bez bufora, 250 h z buforem; rdzeń 39–55% zależnie od definicji; 4 warianty zakresu (136–200 h) | `mvp-scoping.md` |
| Działająca płatność (Red Line 4) | ⚠️ tryb testowy | patrz §2 |
| Uzasadnienie odchylenia od „Startera" (Next.js + Vercel + Supabase) | ⚠️ ADR-003 otwarty | `tech-stack-audit.md` |

## 6. Wniosek merytoryczny z analizy (najważniejszy)

Procedura `kill-the-idea` daje werdykt **PIVOT modelu biznesowego**, a nie produktu. Powody: rynek narzędzi do planowania ekipy jest gęsty i w dużej części darmowy lub tani, a cena 30 zł miesięcznie za ekipę (300–360 zł rocznie) mieści się w zakresie płatnego miejsca w Rallly i Doodle, ale jest 2,5–3 razy wyższa niż roczny plan NextMove i 5–6 razy wyższa niż jednorazowy zakup w TRIPTI.ai (ceny z opisów i serwisów, do weryfikacji). Wszystkie warianty ICE wychodzą w przedziale Low, bo Confidence jest niskie przy braku rozmów. Szczegóły: `plans/zgrani/kill-the-idea.md`, `competitor-audit.md`, `monetization-strategy.md`.

**Zastrzeżenie z przeglądu (30.11.2026):** zamiana abonamentu na pass zmienia tylko model płatności; dystrybucja, „feature a nie produkt", „nice-to-have" i brak bariery wejścia zostają. Jako biznes pomysł jest bliżej ABANDON niż PROCEED WITH CAUTION; pełny pivot musiałby objąć segment lub kanał.

To nie przekreśla zaliczenia: uczciwy PIVOT z warunkami powrotu do „PROCEED WITH CAUTION" jest wynikiem analizy. Niekoniecznie jednak pasuje do założenia „na apce mam zarobić". O tym warto porozmawiać z prowadzącym.

## 7. Następne kroki

1. **Ty:** zdobądź listę wymagań i termin (§4) i wklej do rozmowy.
2. **Ty:** przeczytaj `plans/zgrani/` w kolejności ze spisu treści i zaznacz, czego nie rozumiesz. Dokumenty są **wersją roboczą napisaną z pomocą AI**; to Ty będziesz je bronić.
3. **Ty:** 10 rozmów discovery (skrypt: `icp-persona.md`; kto, kiedy i co napiszesz: `gtm-strategy.md`). Wyniki podmieniają hipotezy w `icp-persona.md`, `job-to-be-done.md` i `ice-ranking.md`.
4. **Decyzja:** czy w pierwszej wersji budujesz AI (Łowca, Strażnik), czy rdzeń bez AI (`mvp-scoping.md`, pytanie 80/20).
5. **Decyzja w Fazie 0:** Better Auth czy logowanie Supabase (ADR-003; rekomendacja robocza w `tech-stack-audit.md`) oraz hosting (ADR-006), po sprawdzeniu warunków planów darmowych.
6. **Wzór ICE w innych planach:** jeśli plik `plans/selfcare-app/Pomysły/pomysly-i-ranking.md` jest Twój, popraw wynik na (I×C×E)/10 (relacja agenta; nie sprawdzano bezpośrednio).
7. **Dwa foldery:** aplikacja, `CLAUDE.md` i `docs/` należą do folderu `zgrani`, a analiza `plans/zgrani/` do kopii repozytorium wykładowcy. Agent w VS Code czyta tylko otwarty folder, więc wskazuj mu właściwy.

## 8. Przegląd niezależnego agenta (30.11.2026) i co z niego wynikło

Agent w VS Code przejrzał `plans/zgrani/` w trybie odczytu. Każde jego twierdzenie sprawdziłem w szablonach wykładowcy i w naszych plikach. Wynik: większość uwag trafna (liczby MVP, porównanie cen, brak założeń kosztów, braki względem szablonów, sprzeczności), kilka wymagało doprecyzowania. Wprowadzone poprawki: `plans/zgrani/README.md`, sekcja „Historia zmian".

Pytania, na które odpowie tylko prowadzący (dodatkowo do §4):
1. Czy agenci AI muszą być w oddawanej aplikacji i ilu (decyduje o wariancie zakresu 154 h albo 186–200 h)?
2. Czy płatność w trybie testowym wystarczy, czy jest wymagana?
3. Czy cztery warianty jednego pomysłu zastępują 8–10 koncepcji z `idea-generation`?
4. Czy hipotetyczne snapshoty ICP i JTBD są dopuszczalne, czy rozmowy są obowiązkowe?
5. Czy progi pilotażu (3 z 4 ekip w 24 h, 80% odpowiedzi, 50% „Przydatne") są akceptowane?

## 9. Porównanie z folderami w repozytorium prowadzącego (analiza 30.11.2026)

Przeczytałem wszystkie 12 folderów w `plans/` (87 plików Markdown, brak kodu i brak linków do wdrożonych aplikacji) oraz pełną historię repozytorium (zob. `git log`). **Ograniczenia:** w repozytorium nie ma ocen, więc nie da się sprawdzić, które projekty zostały zaliczone; folder `smieciarka-app` ma status „Gotowy do MVP / Do oceny", dwa inne „W trakcie analizy". To materiały z poprzedniego semestru (sty–mar 2026, jeszcze na starych plikach `WF_*`); wymagania na rok 2026/27 mogą się różnić.

| Folder | Kto | Pliki | Procedury z 12 | Uwagi |
|---|---|---|---|---|
| `neuroathlete` | student; README: przedmiot „Tworzenie aplikacji mobilnych" | 19 | 12 (dwa zestawy plików) | AI wykluczone z MVP |
| `marta-gidynska` (BookClub Pro) | studentka | 14 | 9 | brak monetyzacji, stacku i zasobów; MVP 40–50 h; dołączanie przez link bez rejestracji |
| `ZGZR` (LookApp) | dwie studentki | 12 | 10 | brak idea-generation i ice-ranking; Stripe tylko w planie |
| `smieciarka-app` | studentka | 12 | 7 plus architektura i wdrożenie | status „Do oceny" |
| `selfcare-app` (SkillReclaim) | student | 9 | 7 | |
| `rezerwacja uslug` | studentka | 4 | 3 | pliki po ok. 0,7 KB |
| `email-validator` | student | 5 | 2 niepuste | `competitor-analysis.md` ma 0 B, raport kill-the-idea to skopiowana procedura |
| `ethical-code-generator`, `legal-ai-document-generator`, `scroll-to-give`, `grant-radar`, `ai-academic-reviewer` | **przykłady prowadzącego**, nie projekty studentów | 1–4 | 1–4 | README pierwszego: „jedynie przykład… niepełna dokumentacja"; ostatni podpisany „SaaS Architect & Business Auditor (Kilo Code)" |

`plans/zgrani/` pokrywa wszystkie 12 procedur i objętościowo dorównuje tylko BookClub Pro. Konwencja nazw (kebab-case, plik na procedurę, `README.md` jako indeks) jest zgodna z wymogiem z commita z 16.11.2026; nazwy w folderach studentów są niejednolite.

**Co z tego wynika dla pytań do prowadzącego**

| Pytanie | Co pokazuje repozytorium | Wniosek |
|---|---|---|
| Agenci AI | README, `SKILL.md` i `AGENTS.md` nie wymagają agentów. W 7 folderach studenckich nie ma agenta AI: AI jest opcjonalną funkcją (LookApp: usuwanie tła i dopasowanie), pivotem (BookClub Pro) albo jest wykluczone z MVP (NeuroAthlete). Agentów mają tylko przykłady prowadzącego. | Zadanie dokumentacyjne agentów nie wymaga. Czy wymaga ich budowa strony na kursie, repozytorium nie rozstrzyga: **pytanie zostaje**. |
| Płatność | Żaden folder nie ma działającej płatności (w repozytorium nie ma kodu). Stripe jest w planach (LookApp); `rezerwacja uslug` wycina płatności online z MVP, a `scroll-to-give` odkłada Stripe na późniejszą wersję. | W analizie płatność w trybie testowym to więcej niż w przykładach. Czy w aplikacji musi działać, jest nieznane: **pytanie zostaje**. |
| 8–10 koncepcji | `idea-generation` mają 3 z 7 folderów studenckich: 10 pomysłów (BookClub Pro), 10 (SkillReclaim), 3 (NeuroAthlete). Pozostałe 4 zaczynają od wybranego pomysłu. | Cztery warianty mieszczą się w zakresie obserwowanym. **Pytanie można pominąć**, odstępstwo jest opisane w `idea-generation.md`. |
| Rozmowy z użytkownikami | Żaden folder nie opisuje przeprowadzonej rozmowy. Persony i JTBD to hipotezy z zaplanowanymi rozmowami (BookClub Pro: 5 rozmów, próg 3 z 5; LookApp: „10 user interviews" jako krok). | Hipotezy z planem rozmów są normą w przykładach. Czy rozmowy są obowiązkowe, nie wynika: **pytanie zostaje, w skróconej formie**. |
| Progi pilotażu | Żaden folder nie definiuje pilotażu z progami, tylko listy KPI. | Pilotaż i jego progi to nasz dodatek; **nie trzeba pytać prowadzącego**. |
| Forma oddania | Historia: w sty 2026 projekty trafiały przez pull requesty (numery do #15) z gałęzi o nazwach typu `ZGZR`, `self-care-app`, scalane przez prowadzącego (jeden PR scaliła sama studentka), część przez commity i wgrywanie plików w przeglądarce. Wygląda to na dostęp zapisu studentów do repozytorium prowadzącego (wniosek z nazw gałęzi, niezweryfikowany). | Zapytać, czy mam dostęp zapisu, czy robię fork i pull request. |

Folder `marta-gidynska` (BookClub Pro) to sąsiednia nisza (koordynacja grupy, konkurencja: Doodle i WhatsApp); jej MVP pozwala dołączyć przez link bez rejestracji (3 h). To punkt odniesienia dla otwartej decyzji o głosowaniu gościa w ZGRANI; zakres w naszym szacunku (24–40 h) jest szerszy, więc liczb nie należy porównywać wprost.
