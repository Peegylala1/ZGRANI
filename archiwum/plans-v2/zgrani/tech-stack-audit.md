# Tech Stack Audit — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). Oceny w tabeli 4 osi są **własnymi, subiektywnymi szacunkami**, a nie pomiarem. Warunki planów darmowych dostawców (limity, użycie komercyjne) **nie były sprawdzane 29.11.2026** i trzeba je zweryfikować przed wyborem.*

> **Zasada procedury:** najlepszy stack to ten, który uruchamia MVP w 4–8 tygodni, a nie najmodniejszy. „Starter" (Next.js, Vercel, Supabase) jest **zaleceniem, nie wymogiem**; odchylenie wolno, jeśli uzasadnimy je czasem do MVP i kosztem.

## 1. Audyt Constraints

### Background dewelopera

Autorka jest początkująca (deklaracja) i uczy się z asystentem AI. Według tabeli procedury: Junior → **Next.js + Vercel + Supabase** (najmniejsza krzywa uczenia). 🚩 Czerwona flaga z procedury: nie uczyć się narzędzi „na przyszłość" na MVP.

### Budżet infrastruktury

Założenie robocze: 80 zł miesięcznie na hosting i 5 zł na domenę. Przy kursie 4,0 hosting to **$20,00** (równo na granicy pasma „0–20 USD miesięcznie" z procedury, nie poniżej), a z domeną 85 zł = **$21,25** (powyżej). To założenie ostrożne; na planach darmowych hosting może kosztować 0 zł, ale ich warunki użycia komercyjnego nie były sprawdzane. Do rozstrzygnięcia w ADR-006. Pasmo „Vercel + Supabase Free + Stripe" w procedurze obejmuje ok. 1 tys. aktywnych użytkowników miesięcznie, co dla naszej skali (kilkadziesiąt ekip) wystarcza z dużym zapasem.

### Wymogi operacyjne

- **Uptime SLA 99,9%:** nie obiecujemy (jedna osoba, brak wsparcia 24/7).
- **Dane wrażliwe:** dane osobowe osób z ekip, możliwi nastolatkowie, pseudonimizacja przy wysyłce do modelu; to **GDPR/PII**, więc szyfrowanie, kopie zapasowe i audyt są wymagane (patrz [opis-projektu.md](opis-projektu.md)).
- **Real-time:** niepotrzebny (odświeżenie po akcji wystarczy).
- **Batch:** limity i liczniki, nic cięższego.

## 2. Monolit

Zawsze monolit dla solo deva. Jedna aplikacja Next.js (frontend, route handlers, Server Actions) plus baza i zewnętrzne API.

## 3. Wybrany stack względem „Startera"

| Warstwa | Starter (procedura) | ZGRANI (propozycja) | Odchylenie? |
|---|---|---|---|
| Frontend | Next.js + Tailwind | Next.js (App Router) + TypeScript + Tailwind | nie |
| Backend | API Routes Next.js | Route handlers i Server Actions | nie |
| Baza | Supabase (PostgreSQL) | PostgreSQL od pierwszego dnia (hostowany lub w kontenerze lokalnie) przez Drizzle lub Prisma | opcjonalnie; Supabase pasuje |
| Uwierzytelnianie | NextAuth lub Supabase | **do rozstrzygnięcia (ADR-003):** Better Auth albo logowanie Supabase | **tak, jeśli Better Auth** |
| Płatności | Stripe (Paddle przy VAT w UE) | operator do wyboru (ADR-009), w MVP tryb testowy | do ustalenia |
| E-mail | Resend / SendGrid | poczta transakcyjna (Resend lub inna): w MVP potwierdzenie konta i reset hasła, w fazie B przypomnienia | nie |
| Błędy | Sentry (free) | Sentry (free) | nie |
| **AI** | — | `@anthropic-ai/sdk` po stronie serwera, jeden silnik `runAgent()` | **dodatek** (wymóg kursu) |
| Walidacja | — | `zod` | dodatek |
| Testy | — | Vitest, Playwright | dodatek (wymóg jakości) |

### ADR-003: Better Auth czy logowanie Supabase

Według dokumentu koncepcji projektu (plik poza tym folderem; źródło: wpis w sekcji „Źródła" poniżej): Auth.js jest od września 2025 utrzymywany przez zespół Better Auth, a nowe projekty są kierowane do Better Auth. Twierdzenie koncepcji, że Better Auth „należy dziś do Vercel", **jest niezweryfikowane** (wpis o Auth.js tego nie potwierdza). Better Auth wymaga bazy danych, którą i tak mamy, i integruje się z Drizzle.

| | Supabase Auth | Better Auth |
|---|---|---|
| Zgodność z „Starterem" procedury | ✅ | ❌ (odchylenie do uzasadnienia) |
| Liczba usług | 0 dodatkowych, jeśli baza w Supabase | 0 (biblioteka), ale baza gdzie indziej |
| Czas do MVP (hipoteza) | krótszy: gotowe logowanie i zaproszenia | dłuższy |
| Ryzyko | zależność od dostawcy | nowy właściciel, możliwe zmiany warunków |
| Wymienialność | `getSession()` jako cienka warstwa | `getSession()` jako cienka warstwa |

**Rekomendacja robocza:** jeśli baza i tak będzie w Supabase, **Supabase Auth jest tańszym wyborem** (zgodny ze Starterem, mniej własnego kodu). Better Auth wybieramy, jeśli baza będzie gdzie indziej (np. lokalny kontener, inny hosting) lub pojawi się wymóg niezależności od jednego dostawcy. Decyzja należy do autorki i wymaga sprawdzenia aktualnych warunków Supabase (nie sprawdzano).

## 4. Framework oceny (4 osie, 1–10)

TTI = czas wdrożenia (10 = weekend), OB = obciążenie operacyjne (10 = zero utrzymania), CS = skalowanie kosztów (10 = liniowo), DF = znajomość dewelopera (10 = ekspert). `Score = (TTI + OB + CS + DF) / 4`. **DF to założenie dla początkującej osoby uczącej się z asystentem.**

| Komponent | TTI | OB | CS | DF | Score |
|---|---|---|---|---|---|
| Next.js + TypeScript + Tailwind | 8 | 8 | 8 | 4 | 7,0 |
| Hosting (Vercel lub podobny) | 9 | 9 | 6 | 5 | 7,25 |
| PostgreSQL (Supabase) | 8 | 8 | 7 | 3 | 6,5 |
| Auth: Supabase Auth | 8 | 8 | 8 | 3 | 6,75 |
| Auth: Better Auth | 6 | 6 | 9 | 2 | 5,75 |
| API modelu (`@anthropic-ai/sdk`) | 7 | 7 | 6 | 3 | 5,75 |
| Płatności (Checkout) | 7 | 7 | 7 | 3 | 6,0 |
| Sentry (free) | 9 | 9 | 9 | 4 | 7,75 |
| Poczta transakcyjna (Resend) | 9 | 9 | 8 | 4 | 7,5 |

CS dla hostingu = 6, bo warunki planu darmowego dla użycia komercyjnego **nie zostały sprawdzone** i mogą wymusić płatny plan. CS dla API modelu = 6, bo koszt jest zależny od użycia (limity i twardy limit wydatków to łagodzą).

## 5. Złote reguły (Red Lines)

| Reguła | Stan |
|---|---|
| Nieznane narzędzie „na przyszłość" | ✅ brak (Plan B i pogoda są w fazie B, nie w MVP) |
| Nie więcej niż 8 serwisów (każdy = punkt awarii) | ⚠️ **MVP: ok. 7–8, na granicy limitu** (hosting, baza, API modelu, płatności, Sentry, poczta, oEmbed TikTok i Meta; mniej, jeśli baza i logowanie są u jednego dostawcy). **Pełna wersja z fazy B: ok. 10** (dochodzą pogoda, geokodowanie i przypomnienia) — **przekracza limit**; w fazie B trzeba coś odrzucić lub zastąpić |
| Managed service z lock-in bez planu B | ⚠️ logowanie i baza za cienką warstwą (`getSession()`, Drizzle/Prisma), AI jako konfiguracja modelu za `runAgent()` |
| VPS za 3 USD do produkcyjnego SaaS | ✅ nie dotyczy |
| Baza bez backupów | ❌ do skonfigurowania przy wyborze hostingu |
| CDN (szablon: „zawsze", np. Cloudflare w planie darmowym) | ❌ do sprawdzenia, czy wybrany hosting ma wbudowany CDN; inaczej dodać |
| WAF przy danych osobowych (szablon: dane wrażliwe → WAF, szyfrowanie, audyt) | ❌ nie rozważono wcześniej; do sprawdzenia, czy hosting lub CDN w planie darmowym zawiera podstawową ochronę, albo uzasadnić pominięcie przy skali kilkudziesięciu ekip |

**Zawsze (szablon):** kopie zapasowe, CDN, monitoring (Sentry), plan wersjonowania API.

## 6. Wybrany wariant gotowego stacku

Najbliższy: **„Starter"** (Next.js + Vercel + Supabase + płatności + Resend + Sentry) z dodatkiem AI i walidacji. Koszt wg procedury: 0–20 USD miesięcznie; setup 40–60 h; launch 4–6 tygodni; utrzymanie 2–3 h miesięcznie. **Te liczby pochodzą z procedury i dotyczą doświadczonego dewelopera; nasza estymata pełnego MVP to 200 h (warianty 136–200 h, patrz mvp-scoping.md), czyli znacznie więcej** (powody: AI, bezpieczeństwo, dostępność, testy i interfejs z prototypu).

## 7. Migration Path

Miesiące 1–2: Starter. Po trakcji: Professional (Redis do limitów, osobna baza). **Nie planujemy Performance** (poza horyzontem). AI i limity już od startu w bazie, nie w pamięci procesu.

## 8. Tech Debt Flags

🚨 **Działaj teraz:** brak backupów bazy (do konfiguracji), brak testów autoryzacji dla każdego endpointu (rdzeń bezpieczeństwa).
⚠️ **Monitoruj:** liczba usług zewnętrznych (patrz wyżej), brak error trackingu w pętli agenta, zapytania > 100 ms przy kalendarzu.

## 9. Decyzje otwarte (ADR)

- **ADR-002:** PostgreSQL od pierwszego dnia (SQLite odpada, bo nie przetrwa na typowych hostingach bezserwerowych).
- **ADR-003:** Better Auth czy Supabase Auth.
- **ADR-006:** hosting (kryteria: darmowy plan, Postgres, zmienne środowiskowe, HTTPS, **warunki użycia komercyjnego**).
- **ADR-007:** model: Haiku 5.5 czy Sonnet 5.5 (po testach jakości z 20 zestawów dla Łowcy; różnica kosztu ok. 4,6 zł na ekipę miesięcznie). Przed wyborem Haiku sprawdzić w Models API `capabilities.server_tools.web_search.supported`.
- **ADR-009:** operator płatności i forma działalności.
- **ADR-010:** dostawca pogody (darmowy Open-Meteo jest tylko do użytku niekomercyjnego, patrz „Źródła"; licencja komercyjna do potwierdzenia mailem).

## 10. Checklist

- [ ] Time-to-market 4–8 tygodni? **Zależy od dostępnych godzin; patrz [resource-analysis.md](resource-analysis.md)**
- [x] Przewidywalne koszty miesiąca 1/6/12 (z założeniami)
- [ ] Plan B, jeśli coś padnie (AI: fallback bez AI jest w opisie; baza: backupy do ustawienia)
- [ ] Monitoring (Sentry) i backupy
- [ ] Zrozumiałe za 3 miesiące (każda decyzja jako ADR)
- [ ] Bezpieczeństwo (HTTPS, szyfrowanie, sekrety w `.env`, `npm audit`)
- [x] Koszty rosną w przybliżeniu liniowo z liczbą ekip

## [RISKS]

- **Uczenie się wielu narzędzi naraz** przez osobę początkującą (Next.js, TypeScript, Postgres, auth, API modelu, płatności) przy ocenie DF 2–5.
- **Zależność od jednego dostawcy AI** (ceny i obsługa narzędzi mogą się zmienić; model jako konfiguracja).
- **Warunki planów darmowych** (hosting, baza) nie zostały sprawdzone.
- **Liczba usług w fazie B** przekracza limit procedury.
- **Zmiany zależności** (Better Auth, Next.js): `npm audit`, przypinanie wersji, uzasadnienie każdej zależności.

## Źródła (sprawdzone 28.11.2026 w ramach koncepcji projektu, do ponownego sprawdzenia przed wyborem)

- Open-Meteo, warunki użycia (darmowe tylko do użytku niekomercyjnego, atrybucja): https://open-meteo.com/en/terms
- OpenStreetMap, zasady użycia Nominatim (1 zapytanie/s, własny User-Agent, cache, atrybucja): https://operations.osmfoundation.org/policies/nominatim/
- Anthropic, narzędzie wyszukiwania w sieci: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
- Anthropic, cennik API (tokeny, wyszukiwanie $10 za 1000): https://docs.claude.com/en/docs/about-claude/pricing
- Better Auth, wpis „Auth.js dołącza do Better Auth": https://better-auth.com/blog/authjs-joins-better-auth (twierdzenie o przejęciu Better Auth przez Vercel **nie jest tym źródłem potwierdzone**; niezweryfikowane)
- TikTok oEmbed: https://developers.tiktok.com/docs/en/embed-videos; Meta oEmbed bez tokenu: https://developers.facebook.com/blog/post/2026/06/15/tokenless-access-to-meta-oembed-apis/
- Cena komercyjnej licencji pogody ($29 miesięcznie): **brak linku**, do potwierdzenia mailem u dostawcy.

## Następny krok

`resource-analysis` (zrobione) i Faza 0 projektu: wybór hostingu i uwierzytelniania. **Kluczowe pytanie:** czy baza ma być w Supabase (wtedy Supabase Auth jest naturalny), czy chcesz niezależności od jednego dostawcy za cenę dodatkowej pracy?
