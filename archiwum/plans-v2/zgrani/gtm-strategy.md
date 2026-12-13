# Strategia GTM (Go-To-Market) — ZGRANI

*Stan: 30.11.2026 (poprawione po przeglądzie niezależnego agenta). **Brak jakichkolwiek danych o kanałach, kosztach pozyskania i konwersji.** Wszystko poniżej to hipotezy do przetestowania. Progi w eksperymentach to cele robocze, a nie dane z rynku.*

## 1. Preflight

- **Produkt:** ZGRANI, jedno miejsce na „co, kiedy i kto" dla ekipy znajomych z Copilotem AI.
- **Stage:** Idea / przed MVP.
- **Główny cel GTM (propozycja, poprawiona):** w ciągu 90 dni od startu pracy: 10 rozmów discovery, concierge dla 3 ekip i landing z listą oczekujących (eksperymenty E1–E3, bez kodu aplikacji). **Pilotaż 4 ekip w aplikacji dopiero po MVP**, które przy 10–15 h tygodniowo zajmuje 10–25 tygodni zależnie od wariantu ([resource-analysis.md](resource-analysis.md)); wcześniejsza wersja obiecywała pilotaż w 90 dni, co przeczyło planowi zasobów. Pierwsze płacące ekipy dopiero po wyjaśnieniu spraw prawnych (ADR-009).
- **ICP:** [icp-persona.md](icp-persona.md) (hipoteza).

## 2. Faza badawcza

- **ICP:** nieformalny organizator ekipy 4–8 osób, pełnoletni, mobilny.
- **JTBD:** „zamienić »trzeba się kiedyś spotkać« w zapisany termin" ([job-to-be-done.md](job-to-be-done.md)). Alternatywy: czat, ankiety w komunikatorze, Doodle, When2meet, Howbout, Partiful ([competitor-audit.md](competitor-audit.md)).
- **Value Hypothesis:** mniej wiadomości i krótszy czas ustalenia terminu. **Brak danych o skali**, mierzymy w pilotażu (próg: termin w 24 h w 3 z 4 ekip).

## 3. Pozycjonowanie i messaging

- **One-liner (hipoteza):** „Zgraj ekipę w jednym miejscu: co robicie, kiedy i kto przyjdzie."
- **Trzy korzyści (hipotezy, bez liczb do czasu pomiaru):**
  1. jedno pytanie na osobę zamiast przewijania czatu,
  2. termin liczony za Was, a nie „który wybrał najwięcej osób w czacie",
  3. pomysły i przypomnienia od Copilota bez własnych kont w narzędziach AI.
- **Proof & Trust:** **brak** (nie ma case study, danych z bety ani referencji). Pilotaż ma to zmienić. Uczciwy komunikat o AI: „Pomysły podpowiada AI i może się mylić".
- **Czego nie mówić:** „bez konkurencji", „najtańszy" (nieprawda, patrz audyt).

## 4. Kanały pozyskania

### Wysoki priorytet (testy od razu)

1. **Sieć znajomych i grupa kursowa jako pilotaż i źródło rozmów.** Koszt: czas. To jednorazowy zastrzyk, a nie skalowalny kanał, i **nie dowodzi popytu** (uprzejmość znajomych).
2. **Pętla zaproszeń „Wklej do czatu".** Organizator wysyła ekipie link z podglądem tam, gdzie i tak rozmawiają. To jedyny wbudowany mechanizm wzrostu (hipoteza: każda ekipa tworzy kolejne). **Zależy od tego, czy zaproszeni zechcą założyć konto**, patrz [user-journey-map.md](user-journey-map.md).
3. **Społeczności, w których autorka jest członkiem** (np. koło naukowe, grupy kursowe, kluby): rozmowy i zaproszenie do bety, zgodnie z regulaminami grup, bez spamowania. Koszt: czas.

### Średni priorytet

4. **Treści z katalogu aktywności** (ok. 30 pomysłów domowych): strony „pomysły na wieczór w domu dla N osób". Framework „programmatic SEO" z `idea-generation`. Efekt dopiero po miesiącach i **bez danych o popycie na takie frazy** (sprawdzić narzędziem do słów kluczowych przed inwestycją).
5. **Krótkie treści (TikTok, Instagram)** z pomysłami na weekend: zależą od energii autorki i rynku miejscowego; bez danych, czy przyniosą rejestracje.

### Długoterminowy

6. **Partnerstwa** z miejscami (kawiarnie, planszówki, escape roomy): wymagają dowodu, że ekipy w ogóle chcą miejsc z aplikacji.

### Płatne reklamy

**Nie rekomenduję na tym etapie.** Przychód z ekipy to najwyżej 30 zł miesięcznie, a retencji nie znamy (więc LTV jest nieznane); przy takich założeniach płatny kanał się nie spina ([kill-the-idea.md](kill-the-idea.md), Distribution Hell).

## 5. Model monetyzacji (skrót)

Darmowy rdzeń plus Plus 30 zł za ekipę miesięcznie jako punkt wyjścia; model zdarzeniowy lub sezonowy jako alternatywa do przetestowania. Szczegóły: [monetization-strategy.md](monetization-strategy.md). Hipotezy cenowe: trzy warianty ceny w rozmowach i na landingu.

## 6. Plan uruchomienia (5 punktów)

1. **Pre-launch (tydzień 0–2):** 10 rozmów discovery, landing page z listą oczekujących i trzema wariantami ceny, pytanie o termin i wymagania prowadzącego.
2. **Bramka:** jeśli rozmowy nie pokażą bólu u co najmniej 3 z 10 osób, zmień problem lub wariant ([ice-ranking.md](ice-ranking.md), wariant B lub C).
3. **Pilotaż (po MVP, 2 tygodnie):** 4 ekipy po 3–6 osób, za zgodą uczestników, progi z [mvp-scoping.md](mvp-scoping.md).
4. **Wnioski:** pokaż wynik, także słaby (zasada projektu), i zdecyduj: Tier 2, pivot (model zdarzeniowy) lub zamknięcie.
5. **Post-pilot (0–90 dni):** pierwsze zaproszenia poza znajomymi (przez kanały 2–3), pomiar konwersji ścieżki, dopiero potem decyzja o płatnościach i pierwszych płacących ekipach po rozstrzygnięciu spraw prawnych.

## 7. KPI

- **Acquisition:** liczba rozmów, zapisy na listę oczekujących, rejestracje organizatorów. CAC: **brak danych**.
- **Activation:** % ekip ustalających termin w 24 h (próg 3 z 4), % osób odpowiadających bez przypomnienia (próg 80%).
- **Revenue:** deklaracje gotowości zapłaty (min. 2 z 4 ekip); MRR dopiero po uruchomieniu płatności.
- **Retention:** ekipy, które utworzyły drugą aktywność w ciągu 14 dni (do pomiaru).

## 8. Eksperymenty (pierwsze 90 dni, priorytet wg ICE)

ICE = (Impact × Confidence × Ease) / 10; oceny subiektywne.

| # | Eksperyment | Hipoteza | Metryka sukcesu (cel roboczy) | Zasoby | ICE |
|---|---|---|---|---|---|
| E1 | **10 rozmów discovery** | organizatorzy odczuwają ból i podadzą formę płatności | ≥ 3 z 10 opisuje ból i podaje cenę lub formę; ≥ 5 wskazuje, czego brakuje w obecnym narzędziu | ok. 10 h, 0 zł | 31,5 (I7 C5 E9) |
| E2 | **Concierge dla 3 ekip** (arkusz zamiast aplikacji) | ból da się zmniejszyć nawet ręcznie | ≥ 2 z 3 ekip ustala termin w ≤ 24 h | ok. 6 h, 0 zł | 19,6 (I7 C4 E7) |
| E3 | **Landing + lista oczekujących + 3 warianty ceny** | ktoś zostawi e-mail i wybierze wariant | ≥ 20 zapisów w 7 dni (próg do skorygowania po rozmowach; brak danych o ruchu) | ok. 6 h, ok. 0 zł | 19,2 (I6 C4 E8) |
| E4 | **Pilotaż 4 ekip w aplikacji** | progi z mvp-scoping.md zostaną osiągnięte | 3 z 4 ekip termin w 24 h; ≥ 80% odpowiada bez przypomnienia; ≥ 50% „Przydatne" | po zbudowaniu MVP | 12,8 (I8 C4 E4) |
| E5 | **Pętla „Wklej do czatu"** | zaproszeni klikną i zarejestrują się | odsetek rejestracji po kliknięciu: zmierzyć, cel ustalić po pilotażu | wymaga MVP | 12,6 (I6 C3 E7) |

Kolejność ICE: E1 → E2 → E3 → E4 → E5. E1–E3 nie wymagają kodu aplikacji i mogą ruszyć od razu, równolegle z Fazą 0.

**Liczba eksperymentów:** szablon `gtm-strategy` mówi w §8 o 6–8 eksperymentach, a w „Formacie wyjściowym" o 5. Wybrano 5 (zgodnie z formatem wyjściowym); szósty, jeśli potrzebny, to test wariantu segmentowego z [kill-the-idea.md](kill-the-idea.md) (rozmowy z organizatorami cyklicznych grup).

### Kalendarz treści na 3 miesiące (szkic; hipotezy, bez danych o popycie na frazy)

Szablon wymaga kalendarza przy kanale treści. Kanał ma średni priorytet, więc szkic jest krótki; przed inwestycją sprawdzić popyt na frazy narzędziem do słów kluczowych (brak danych).

| Miesiąc | Treść | Cel |
|---|---|---|
| 1 | 4 teksty z katalogu aktywności, jeden tygodniowo (np. pomysły na wieczór w domu dla 4, 6 i 8 osób) | sprawdzić, czy ktokolwiek je znajduje i otwiera |
| 2 | bezpłatne narzędzie „wylosuj pomysł dla ekipy" (prosty generator z katalogu) z linkiem do ZGRANI | zapisy organizatorów |
| 3 | porównanie sposobów umawiania się (czat, ankieta, aplikacja) oparte na wynikach rozmów discovery | pozycjonowanie, zbieranie zapisów |

### Społeczności (do uzupełnienia przez autorkę)

Konkretnych grup nie podaję, bo ich nie znam i nie badałem. Do wypełnienia **Twoimi** miejscami: grupa kursowa i roczniki, koło naukowe lub organizacja studencka, akademik, klub sportowy lub hobbystyczny, w którym ktoś organizuje spotkania, grupy miejskie. Dla każdej: czy regulamin pozwala na zaproszenie do bety, kto jest moderatorem, ile osób. Bez spamowania.

### Dwa warianty landing page (A/B, hipotezy)

- **A (funkcja):** „Zgraj ekipę w jednym miejscu: co robicie, kiedy i kto przyjdzie."
- **B (ból):** „Koniec z »to kiedy się spotykamy?« w czacie. Ustalcie termin w jednym miejscu."

Test: który wariant zbiera więcej zapisów na listę oczekujących (przy małym ruchu różnica nie będzie istotna statystycznie; to sygnał, nie dowód).

## 9. Checklista operacyjna

- [ ] Landing page z CTA i trackingiem (UTM lub zdarzenia)
- [ ] Onboarding 1–3 kroki do pierwszej wartości
- [ ] Proste zdarzenia analityczne (rejestracja, A1, A2) bez zbędnych danych osobowych
- [ ] Arkusz na leady i follow-up (zgoda na kontakt)
- [ ] Szablony wiadomości (zaproszenie do rozmowy, zaproszenie do pilotażu)

## 10. Feedback Loop

- Rozmowy 1:1 z uczestnikami pilotażu po 14 dniach.
- Krótka ankieta po ustaleniu terminu („Czy pisaliście o tym w czacie?" — próg pilotażu).
- Przegląd tygodniowy: co zmierzyliśmy, co zmieniamy.

## [RISKS]

- **Brak kanału poza znajomymi.** To główne ryzyko całej analizy (Distribution Hell).
- **Pętla zaproszeń zależy od decyzji o koncie** (głosowanie gościa przesunięte do fazy C).
- **Uprzejmość znajomych** zniekształci wyniki rozmów i pilotażu.
- **Prywatność przy pilotażu:** zgoda uczestników, usunięcie kont po pilotażu, uwaga na nastolatków.
- **Pierwsze płacące ekipy** wymagają wcześniejszego rozstrzygnięcia spraw prawnych i podatkowych (to nie jest porada prawna).

## Następny krok

Rozmowy discovery (E1) i landing (E3) równolegle z Fazą 0. **Kluczowe pytanie:** do kogo wyślesz pierwsze 5 zaproszeń na rozmowę w tym tygodniu i co dokładnie napiszesz, żeby nie zabrzmiało jak prośba o przysługę dla znajomej?
