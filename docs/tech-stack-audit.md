# Tech Stack Audit — ZGRANI

*Stan: 14.12.2026. Procedura: `tech-stack-audit`. Informacje o planach darmowych, cennikach i ograniczeniach platform wymagają sprawdzenia w aktualnej dokumentacji przed wdrożeniem.*

## 1. Audyt ograniczeń

- **Background:** autorka zna podstawy HTML, CSS i JavaScript, tworzyła już strony internetowe i dobrze współpracuje z asystentem AI; pracuje w VS Code na Macu z asystentem AI. Stack musi mieć dużo dokumentacji i przykładów.
- **Budżet infrastruktury:** pilotaż na planach darmowych; po pilotażu do ok. $20 miesięcznie (czerwona linia szablonu).
- **Wymogi operacyjne:** brak supportu 24/7, dane osobowe ekip (RODO), dwa procesy AI z limitami kosztów i akceptacją człowieka dla wpisów Zwiadowcy.

## 2. Monolit czy mikroserwisy

**Monolit** (jedna aplikacja Next.js). Mikroserwisy nie mają uzasadnienia przy jednej osobie i kilkudziesięciu ekipach.

## 3. Warstwy stacka

| Warstwa | Wybór | Dlaczego | Alternatywa |
|---|---|---|---|
| Frontend | Next.js + TypeScript + Tailwind CSS | stack „Starter” z procedury, dużo materiałów | — |
| Backend | Server Actions i route handlers w Next.js | jeden projekt, jedno wdrożenie | osobne API: niepotrzebne |
| Baza danych | PostgreSQL w Supabase | relacje (ekipy, osoby, pomysły, głosy, terminy), logowanie w tym samym miejscu | Neon + osobne logowanie |
| Logowanie | Supabase Auth (link e-mail) | brak haseł, mniej obsługi | Better Auth |
| Hosting | Vercel | integracja z Next.js | Netlify, Render |
| AI | API Claude: Łowca (pętla narzędzi), Rozpakowywacz (pojedyncze wywołanie ze strukturą), Zwiadowca (w MVP uruchamiany przyciskiem raz w tygodniu) | cennik i tokeny Zwiadowcy do sprawdzenia; osobno przyjęto koszt wyszukiwania 10 USD/1000 zapytań | — |
| Dane dla Łowcy | rolki ekipy + katalog budowany przez Zwiadowcę; nowe wpisy wymagają akceptacji autorki | dane publiczne z 1 źródła w Szczecinie (w MVP), bez automatycznej publikacji | konkretne źródła, dozwolona metoda dostępu i stabilność danych: do sprawdzenia |
| Walidacja danych | zod | bezpieczne wejście i wyjście agenta | — |
| Kalendarz | kalendarz ekipy w ZGRANI ze statusem „wstępny”; akceptacja organizatora lub większości; .ics po zatwierdzeniu | bez automatycznego zapisu do kalendarzy prywatnych | remis/quorum i testy .ics w strefach czasowych |
| Podgląd rolek | oEmbed TikToka; Instagram wymaga tokenu Meta | podgląd bez pobierania treści | sam link + notatka |
| Udostępnianie Android | Web Share Target w zainstalowanej PWA | przekazanie linku z menu systemowego | obsługa przez docelową przeglądarkę do sprawdzenia |
| Udostępnianie iOS | gotowy Skrót „Dodaj do ZGRANI” | przekazanie linku z menu Udostępnij | konfiguracja i działanie Skrótu do testu na urządzeniu |
| Zadanie cykliczne (Tier 2) | automatyczne uruchamianie Zwiadowcy; w MVP przycisk w panelu autorki | scheduler platformy; konkretny mechanizm i cena do sprawdzenia | retry, logi, limity, awarie źródeł |
| Testy | Vitest, Playwright | jednostkowe i E2E | — |
| Monitoring | logi Vercel + Sentry (plan darmowy, do sprawdzenia) | błędy produkcyjne | — |

**Udostępnianie z telefonu:** na Androidzie pełny zakres zakłada Web Share Target w zainstalowanej PWA; na iPhonie — gotowy Skrót „Dodaj do ZGRANI” w menu Udostępnij, zamiast zakładać obsługę Web Share Target przez Safari. Wklejenie linku działa jako fallback na wszystkich urządzeniach. **Do przetestowania:** działanie obu ścieżek na urządzeniach docelowych oraz aktualne zasady oEmbed TikToka i Instagrama przed budową.

## 4. Ocena komponentów (TTI, OB, CS, DF, skala 1–10)

TTI = czas wdrożenia, OB = obciążenie utrzymaniem, CS = skalowanie kosztów, DF = znajomość przez autorkę (oceny subiektywne; DF dla osoby znającej podstawy HTML, CSS i JavaScript, pracującej z AI). Score = (TTI + OB + CS + DF) / 4.

| Komponent | TTI | OB | CS | DF | Score |
|---|---|---|---|---|---|
| Next.js + TypeScript + Tailwind | 7 | 8 | 9 | 4 | 7,0 |
| Supabase (PostgreSQL + Auth) | 8 | 7 | 7 | 3 | 6,25 |
| Vercel | 9 | 9 | 7 | 5 | 7,5 |
| API Claude: dwa procesy agentowe + ekstrakcja strukturalna | 5 | 5 | 7 | 3 | 5,0 |
| zod | 8 | 9 | 10 | 4 | 7,75 |
| Pliki .ics | 9 | 10 | 10 | 4 | 8,25 |
| oEmbed TikToka/Instagrama | 7 | 6 | 9 | 3 | 6,25 |
| Vitest + Playwright | 6 | 8 | 10 | 3 | 6,75 |
| Zadanie cykliczne Zwiadowcy (Tier 2; scheduler + retry/logi) | 6 | 6 | 8 | 4 | 6,0 |
| Odczyt i normalizacja źródła wydarzeń (w MVP 1) | 5 | 4 | 6 | 2 | 4,25 |
| Web Share Target (Android/PWA) | 5 | 5 | 9 | 2 | 5,25 |
| Skrót iOS „Dodaj do ZGRANI” | 4 | 4 | 10 | 2 | 5,0 |
| Kalendarz ekipy: wstępny wpis, zatwierdzenie, późniejszy .ics | 5 | 6 | 9 | 3 | 5,75 |

Oceny nowych komponentów są szacunkami, nie wynikają z prototypu. Najniższe DF (Supabase, AI, wyszukiwanie, share integrations i testy) to miejsca wymagające najpierw małych testów technicznych i pracy z dokumentacją.

## 5. Złote reguły (Red Lines)

- **Zawsze:** kopie zapasowe bazy (w planie darmowym Supabase do sprawdzenia, w razie braku: eksport ręczny co tydzień), CDN (zapewnia Vercel), monitoring błędów, wersjonowanie API (dotyczy tras używanych przez agenta).
- **Dane osobowe:** Row Level Security w Supabase dla każdej tabeli; WAF: ochrona platformy Vercel w pilotażu, decyzja o dodatkowej po pilotażu.
- **AI:** klucz API tylko na serwerze, limit wydatków w konsoli dostawcy, limit uruchomień Łowcy na ekipę, do modelu trafiają pseudonimy zamiast imion.
- **Linki z internetu:** podgląd tylko przez oficjalne oEmbed; żadnego pobierania stron przez serwer z adresów podanych przez użytkownika (ochrona przed SSRF).

## 6. Gotowy stack

Wybrany: **Starter** (Next.js + Vercel + Supabase) z procedury, bez Stripe w MVP, bo ZGRANI nie pobiera płatności od użytkowników.

## 7. Migration Path

Po pilotażu i potwierdzeniu użycia: płatne plany hostingu/bazy, jeśli limity darmowych planów nie wystarczą; odporniejszy scheduler/kolejka dopiero przy wykazanej potrzebie. Pełna synchronizacja z prywatnymi kalendarzami pozostaje poza MVP.

## 8. Tech Debt Flags

- Brak natywnej aplikacji (ograniczenie „Udostępnij” na iPhonie).
- Zależność od zasad oEmbed TikToka i Meta.
- Algorytm terminu w kodzie wymaga testów dla stref czasowych i zmian czasu.
- Źródła Zwiadowcy mogą nie udostępniać stabilnego, dozwolonego automatycznego odczytu; brak potwierdzenia źródeł oznacza, że nie należy wdrażać scrapingu.
- Pomyłki w datach, cenach i duplikatach wymagają podglądu/akceptacji autorki i ścieżki poprawy.
- Web Share Target i Skrót iOS mają różne ograniczenia; wklejenie linku pozostaje fallbackiem.
- Dwa procesy AI (a po MVP zadanie cykliczne) zwiększają powierzchnię awarii oraz koszt utrzymania.

## 9. Checklist

- [x] Stack wybrany i uzasadniony
- [ ] Sprawdzone warunki planów darmowych (użycie komercyjne, kopie zapasowe)
- [ ] Sprawdzone zasady oEmbed TikToka i Instagrama
- [ ] Sprawdzone Web Share Target i Skrót iOS na urządzeniach docelowych
- [ ] Potwierdzone 1 publiczne źródło (w MVP) i dozwolona metoda dostępu
- [ ] Zweryfikowany cennik wyszukiwania i koszt tokenów Zwiadowcy (scheduler w Tier 2)
- [ ] Limit wydatków na API ustawiony

## [RISKS]

- Plany darmowe mogą nie pozwalać na użycie komercyjne; po starcie przychodu trzeba przejść na płatne.
- Nauka Next.js i Supabase równocześnie wydłuży czas budowy.
- Zmiany w API platform społecznościowych.

## Następny krok

[resource-analysis.md](resource-analysis.md).

**Kluczowe pytanie:** czy przed budową uda się potwierdzić na telefonach z Androidem i iOS udostępnianie oraz jedno publiczne źródło wydarzeń w Szczecinie z dozwolonym odczytem?
