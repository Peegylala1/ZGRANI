# Idea Generation — ZGRANI

*Stan: 14.12.2026. Procedura: `idea-generation` (skill `saas-architect`). Pomysł ZGRANI pochodzi od autorki; ten dokument zbiera koncepcje rozważone w trakcie pracy nad projektem (28.11–14.12.2026) i pokazuje, jak wybrano ostateczny kierunek. Oceny to hipotezy, bez danych od użytkowników.*

## 1. Faza wywiadu (ankieta dla niedoświadczonego twórcy)

| # | Pytanie | Odpowiedź autorki |
|---|---|---|
| 1 | Co już wiesz o kodowaniu? | podstawy HTML, CSS i JavaScript; tworzyła już strony internetowe |
| 2 | Ulubione narzędzia, AI | dobrze współpracuje z asystentem AI (Claude, Copilot w VS Code) |
| 3 | Czas i zasoby | 8–9 tygodni na budowę, ok. 18 h tygodniowo; Mac, VS Code; budżet: darmowe plany usług i limit API ok. 20 zł (szczegóły: brak danych) |
| 4 | Co Cię interesuje, jaki problem denerwuje? | znajomi wysyłają sobie rolki z pomysłami na wspólny czas, a spotkania i tak się nie odbywają |
| 5 | Dlaczego AI? | wymóg przedmiotu (strona z agentami AI), nauka, a docelowo możliwy zarobek |
| 6 | Pomoc i nauka | prowadzący przedmiot, asystent AI; chce nauczyć się budowy aplikacji z agentami |
| 7 | Mały cel | aplikacja, w której ekipa zamienia rolkę w spotkanie: co robimy, kiedy, kto przychodzi |

Dodatkowe preferencje autorki: aplikacja ma być atrakcyjna dla użytkowników i nie musi zarabiać na każdej funkcji; miasto pilotażu: Szczecin.

## 2. Zastosowane frameworki

- **Micro-SaaS:** jedna funkcja zrobiona dobrze (koncepcja 7).
- **Sidecar SaaS:** narzędzie obok dużego ekosystemu, tu TikToka i Instagrama, z których pochodzą rolki (koncepcje 1 i 7).
- **Programmatic SEO:** strony generowane z danych o wydarzeniach (koncepcja 8).
- **„Boring Business” automation:** powtarzalna organizacja w niszach (koncepcje 3, 5 i 6).

## 3. Koncepcje (8)

| # | Nazwa robocza i one-liner | Why now | Target | Przewaga solo-dev | Monetyzacja (hipoteza) |
|---|---|---|---|---|---|
| 1 | **ZGRANI v6** — od rolki do spotkania: tablica pomysłów ekipy, kafelek z konkretami, termin z zatwierdzeniem, agenci AI | rolki stały się głównym źródłem pomysłów na wspólny czas; modele językowe tanio porządkują opisy | stałe ekipy znajomych 20–35 lat (później rodziny, pary) | mały, lokalny start (Szczecin), gotowe usługi (Supabase, Vercel, API Claude) | darmowe dla użytkowników; prowizje od biletów partnerów |
| 2 | **ZGRANI v1** — planer spotkań ekipy w abonamencie | jw. | ekipy znajomych | jw. | 30 zł miesięcznie za ekipę |
| 3 | **Wyjazdy z zaliczkami** — potwierdzony udział, zaliczki i lista rezerwowa | droższe wyjazdy, ryzyko rezygnacji | organizator wyjazdu 4–15 osób | prosty zakres | 39 zł za wydarzenie |
| 4 | **Gierki sportowe** — zapisy i składki na wynajęte boisko | popularność amatorskiego sportu | organizatorzy gier na orlikach | prosty zakres | prowizja lub abonament |
| 5 | **Integracje w małych firmach** — wybór aktywności, termin i budżet dla zespołu | zespoły hybrydowe rzadziej się widzą | office managerowie, HR w firmach 10–50 osób | B2B, jasny płatnik | ok. 99 zł miesięcznie |
| 6 | **Koła naukowe i samorząd** — cykliczne spotkania, frekwencja, raporty | dostęp autorki do uczelni | organizacje studenckie | łatwy dostęp do rozmów | opłata od uczelni (niepewne) |
| 7 | **Rolka → kalendarz** — jedna funkcja: rolka z wydarzeniem trafia jako wpis do kalendarza | wydarzenia promowane głównie rolkami | osoby zapisujące wydarzenia z rolek | bardzo mały zakres | brak jasnego modelu |
| 8 | **Co robić w Szczecinie** — strony z wydarzeniami tygodnia generowane z katalogu | wyszukiwanie „co robić w weekend” | mieszkańcy Szczecina | dane z jednego katalogu | reklama lub afiliacja biletów |

## 4. Test Solo-Dev (Internal Audit)

| # | Low Support | High Pain | No Viral Dependency | Monetization Clarity | Wynik |
|---|---|---|---|---|---|
| 1 | ✅ zakupy obsługuje partner | ⚠️ czas i odkładane spotkania, nie pieniądze | ⚠️ wartość pojawia się, gdy dołączy ekipa; „Moje pomysły” działa dla jednej osoby | ⚠️ prowizje niepotwierdzone | **wybrany**, ryzyka w [kill-the-idea.md](kill-the-idea.md) |
| 2 | ✅ | ⚠️ | ⚠️ | ❌ abonament za ekipę przegrywa z darmowymi narzędziami | odrzucony (PIVOT) |
| 3 | ⚠️ spory o wpłaty | ✅ realna strata pieniędzy | ✅ | ✅ | odrzucony przez autorkę: zmieniał istotę pomysłu |
| 4 | ⚠️ | ✅ | ✅ | ⚠️ | odrzucony: rynek zapchany (m.in. darmowy Spond) |
| 5 | ✅ | ⚠️ | ✅ | ✅ | odrzucony: inny produkt i inny klient niż chciała autorka |
| 6 | ✅ | ⚠️ | ✅ | ❌ | odrzucony: małe budżety |
| 7 | ✅ | ❌ wygoda | ✅ | ❌ | odrzucony jako produkt, **przejęty jako funkcja ZGRANI** (wstępny wpis do kalendarza) |
| 8 | ✅ | ❌ | ✅ | ⚠️ | odrzucony jako produkt, **możliwy kanał GTM** po MVP (katalog Zwiadowcy) |

## 5. Mechanizm selekcji

Wybrano koncepcję **1 (ZGRANI v6)**: jako jedyna łączy częste użycie (spotkania w domu) z możliwym przychodem (wyjścia), pasuje do celu autorki i wymogu agentów AI. Koncepcje 7 i 8 wchodzą do ZGRANI jako funkcja i kanał. Następny etap: pre-mortem w [kill-the-idea.md](kill-the-idea.md) i porównanie wariantów zakresu w [ice-ranking.md](ice-ranking.md).

## [RISKS]

- Koncepcje pochodzą z jednej niszy (wspólny czas i spotkania), więc lista nie bada innych branż; to świadomy wybór, bo pomysł wyszedł od autorki.
- Oceny w teście Solo-Dev to hipotezy bez rozmów z użytkownikami.
- Wybrany pomysł nie przechodzi testu w pełni (ból bardziej czasowy niż finansowy, zależność od ekipy); dlatego bramka przed budową w [opis-aplikacji.md](opis-aplikacji.md).

## Następny krok

[kill-the-idea.md](kill-the-idea.md).

**Kluczowe pytanie:** czy ból „spotkania się nie odbywają” jest dla ekip na tyle dotkliwy, by zmieniły nawyk wysyłania rolek do czatu?
