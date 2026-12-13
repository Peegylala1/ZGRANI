# Tech Stack Audit — ZGRANI

*Stan: 13.12.2026. Procedura: `tech-stack-audit`. Informacje o planach darmowych i ograniczeniach platform wymagają sprawdzenia w aktualnej dokumentacji przed wdrożeniem.*

## 1. Audyt ograniczeń

- **Background:** autorka zna podstawy HTML, CSS i JavaScript, tworzyła już strony internetowe i dobrze współpracuje z asystentem AI; pracuje w VS Code na Macu z asystentem AI. Stack musi mieć dużo dokumentacji i przykładów.
- **Budżet infrastruktury:** pilotaż na planach darmowych; po pilotażu do ok. $20 miesięcznie (czerwona linia szablonu).
- **Wymogi operacyjne:** brak supportu 24/7, dane osobowe ekip (RODO), agent AI z limitem kosztów.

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
| AI | API Claude, model Haiku 5.5 (Sonnet 5.5 tylko jeśli jakość nie wystarczy) | koszt ok. 0,12 zł na ekipę miesięcznie przy założeniach z [monetization-strategy.md](monetization-strategy.md) (ceny: https://docs.claude.com/en/docs/about-claude/pricing, stan 28.11.2026) | — |
| Dane dla Łowcy | rolki ekipy + ręcznie prowadzony katalog wydarzeń i ofert w Szczecinie (tabela w bazie) | brak zależności od zewnętrznych API wydarzeń | API wydarzeń: poza MVP |
| Walidacja danych | zod | bezpieczne wejście i wyjście agenta | — |
| Kalendarz | generowanie plików .ics | działa z Google, Apple, Outlook bez integracji | API Google Calendar: Tier 3 |
| Podgląd rolek | oEmbed TikToka; Instagram wymaga tokenu Meta | podgląd bez pobierania treści | sam link + notatka |
| Testy | Vitest, Playwright | jednostkowe i E2E | — |
| Monitoring | logi Vercel + Sentry (plan darmowy, do sprawdzenia) | błędy produkcyjne | — |

**Udostępnianie z telefonu:** aplikacja webowa zainstalowana jako PWA może przyjmować „Udostępnij” na Androidzie (Web Share Target), ale na iPhonie Safari tego nie obsługuje. Na start: **wklejenie linku** na wszystkich urządzeniach; „Udostępnij” jako ulepszenie dla Androida. **Niepotwierdzone:** obsługę Web Share Target w przeglądarkach i zasady oEmbed TikToka i Instagrama trzeba sprawdzić w aktualnej dokumentacji przed budową.

## 4. Ocena komponentów (TTI, OB, CS, DF, skala 1–10)

TTI = czas wdrożenia, OB = obciążenie utrzymaniem, CS = skalowanie kosztów, DF = znajomość przez autorkę (oceny subiektywne; DF dla osoby znającej podstawy HTML, CSS i JavaScript, pracującej z AI). Score = (TTI + OB + CS + DF) / 4.

| Komponent | TTI | OB | CS | DF | Score |
|---|---|---|---|---|---|
| Next.js + TypeScript + Tailwind | 7 | 8 | 9 | 4 | 7,0 |
| Supabase (PostgreSQL + Auth) | 8 | 7 | 7 | 3 | 6,25 |
| Vercel | 9 | 9 | 7 | 5 | 7,5 |
| API Claude (Haiku 5.5) z pętlą narzędzi | 6 | 7 | 8 | 3 | 6,0 |
| zod | 8 | 9 | 10 | 4 | 7,75 |
| Pliki .ics | 9 | 10 | 10 | 4 | 8,25 |
| oEmbed TikToka/Instagrama | 7 | 6 | 9 | 3 | 6,25 |
| Vitest + Playwright | 6 | 8 | 10 | 3 | 6,75 |

Najniższe DF (Supabase, API Claude, testy) to miejsca, gdzie autorka będzie najbardziej polegać na pomocy AI i dokumentacji.

## 5. Złote reguły (Red Lines)

- **Zawsze:** kopie zapasowe bazy (w planie darmowym Supabase do sprawdzenia, w razie braku: eksport ręczny co tydzień), CDN (zapewnia Vercel), monitoring błędów, wersjonowanie API (dotyczy tras używanych przez agenta).
- **Dane osobowe:** Row Level Security w Supabase dla każdej tabeli; WAF: ochrona platformy Vercel w pilotażu, decyzja o dodatkowej po pilotażu.
- **AI:** klucz API tylko na serwerze, limit wydatków w konsoli dostawcy, limit uruchomień Łowcy na ekipę, do modelu trafiają pseudonimy zamiast imion.
- **Linki z internetu:** podgląd tylko przez oficjalne oEmbed; żadnego pobierania stron przez serwer z adresów podanych przez użytkownika (ochrona przed SSRF).

## 6. Gotowy stack

Wybrany: **Starter** (Next.js + Vercel + Supabase) z procedury, bez Stripe w MVP, bo ZGRANI nie pobiera płatności od użytkowników.

## 7. Migration Path

Gdy ekip przybędzie: Supabase Pro i Vercel Pro (płatne plany), kolejka zadań dla przypomnień (Tier 2), integracja z API kalendarzy (Tier 3).

## 8. Tech Debt Flags

- Brak natywnej aplikacji (ograniczenie „Udostępnij” na iPhonie).
- Zależność od zasad oEmbed TikToka i Meta.
- Algorytm terminu w kodzie wymaga testów dla stref czasowych i zmian czasu.

## 9. Checklist

- [x] Stack wybrany i uzasadniony
- [ ] Sprawdzone warunki planów darmowych (użycie komercyjne, kopie zapasowe)
- [ ] Sprawdzone zasady oEmbed TikToka i Instagrama
- [ ] Limit wydatków na API ustawiony

## [RISKS]

- Plany darmowe mogą nie pozwalać na użycie komercyjne; po starcie przychodu trzeba przejść na płatne.
- Nauka Next.js i Supabase równocześnie wydłuży czas budowy.
- Zmiany w API platform społecznościowych.

## Następny krok

[resource-analysis.md](resource-analysis.md).

**Kluczowe pytanie:** czy autorka zbuduje logowanie i zabezpieczenia danych w Supabase samodzielnie, czy potrzebuje na to dodatkowego czasu nauki?
