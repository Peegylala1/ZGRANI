# ZGRANI — opis projektu

*Stan: 30.11.2026 (spójność z wersją 2 planu). Źródło: koncepcja projektu i dokumentacja UX/IA autorki (prototyp, 17 ekranów).*

## Cel produktu

ZGRANI to aplikacja webowa, w której grupa znajomych w jednym miejscu ustala wspólne aktywności, głosuje na terminy i deklaruje obecność. Zamiast rozproszonych wiadomości w czatach każda osoba dostaje jedno proste pytanie: „Kiedy możesz?". Nazwa gra ze słowem „zgrać się": znaleźć moment, w którym ekipa spotyka się w tym samym miejscu i czasie.

**Produkt w jednym zdaniu:** ekipa ustala w jednym miejscu, co robi i kiedy, a Copilot AI podpowiada pomysły i pilnuje, żeby nikt nie zapomniał odpowiedzieć.

## Użytkownik końcowy

- **Organizator ekipy** (hipoteza): osoba, która zwykle zbiera znajomych, rodzinę lub grupę zainteresowań. Zakłada ekipę, tworzy aktywności i jako jedyna może zapłacić za plan Plus.
- **Uczestnik:** pozostałe osoby w ekipie (do 12). Korzystają za darmo.
- Wiek: proponowane 16+ dla użytkowników i 18+ dla płatnika (do sprawdzenia, RODO).

## Scenariusze

- **S1. Ustalenie terminu** (rdzeń, działa bez AI): organizator tworzy aktywność z 3 możliwymi terminami, ekipa zaznacza, kiedy może, aplikacja liczy najlepszy termin i pokazuje, kto się zapisał, organizator zatwierdza. Sukces: termin ustalony bez jednej wiadomości w czacie.
- **S2. „Nie wiemy, co robić"** (Łowca pomysłów): członek ekipy wkleja link do miejsca z TikToka lub Instagrama i dopisuje jedno zdanie, Łowca rozpoznaje miejsce, dopasowuje je do okolicy i budżetu i dorzuca 2–3 podobne pomysły jako szkice. Sukces: z linku do propozycji gotowej do głosowania w minutę.
- **S3. „Ktoś milczy"** (Strażnik terminów): większość ekipy odpowiedziała, trzy osoby nie. Strażnik pokazuje najlepszy termin i jednozdaniowy kompromis oraz proponuje jedno przypomnienie, które organizator zatwierdza.

## MVP — kluczowe funkcje

1. **Konto i ekipa:** rejestracja, logowanie, zaproszenie linkiem, role (właściciel, członek).
2. **Aktywności z terminami i deklaracjami:** propozycja, głosowanie na terminy, „Będę / Nie będę", zatwierdzenie terminu.
3. **Wspólny kalendarz:** widok miesięczny z oznaczeniem „Zaplanowane" i „Propozycja" oraz wizualizacja nakładania się dostępności („nakładka zgrania").
4. **Łowca pomysłów** (agent z pętlą narzędzi): zakładka „Pomysły", wklejanie linków, szkice od AI.
5. **Strażnik terminów** (przepływ z jednym wywołaniem modelu, nie agent): podpowiedź terminu i jedno przypomnienie.

Funkcje 1–3 muszą działać bez AI. Gdy API modelu jest niedostępne, aplikacja nadal służy do planowania.

## Copilot ZGRANI i zasady AI

Dla użytkownika elementy AI to jeden przycisk „Zapytaj Copilota" z trzema pytaniami: **Co robimy?** (Łowca), **Kiedy?** (Strażnik), **Jak?** (Plan B, po MVP). Zasady:

- **Agent proponuje, człowiek decyduje.** Agenci mają narzędzia tylko do odczytu i do zapisu szkiców. Nie tworzą aktywności, nie zmieniają terminów, nie wysyłają wiadomości.
- **Liczy kod, wyjaśnia model.** Ranking terminów to zwykła, testowana funkcja (`rankSlots`).
- **Model nie wpisuje adresów ani identyfikatorów.** Zwraca odwołanie do wyniku narzędzia, a adres https podstawia kod.
- **`groupId` i `userId` pochodzą z sesji serwera**, nie od modelu.
- **Treść z zewnątrz to dane, nie polecenia** (ochrona przed prompt injection).
- **Użytkownik nie ma kont w narzędziach AI.** Aplikacja używa własnego klucza API po stronie serwera, a limity użycia chronią budżet.
- **Zgoda na AI na dwóch poziomach:** ekipa (właściciel włącza) i osoba („Uwzględniaj mnie w podpowiedziach AI"). Do modelu idą pseudonimy (to pseudonimizacja, nie anonimizacja).

## Model biznesowy (hipoteza)

Darmowy rdzeń plus płatny plan Plus za ekipę. Szczegóły i zastrzeżenia: [monetization-strategy.md](monetization-strategy.md).

## Architektura (high level)

- **Frontend i backend:** Next.js (App Router), TypeScript, Tailwind CSS, walidacja `zod`.
- **Baza:** PostgreSQL od pierwszego dnia.
- **AI:** `@anthropic-ai/sdk` wyłącznie po stronie serwera, jeden silnik `runAgent()` (pętla narzędzi z limitem kroków).
- **Uwierzytelnianie:** do rozstrzygnięcia (Better Auth albo logowanie Supabase), patrz [tech-stack-audit.md](tech-stack-audit.md).
- **Testy:** Vitest i Playwright.

## Prywatność i bezpieczeństwo

Autoryzacja w każdym endpoincie (`requireMembership(groupId)`), zaproszenia z tokenem 128 bitów (w bazie tylko hash), ochrona przed XSS, SSRF i CSRF, limity kosztów na trzech poziomach (osoba, ekipa, aplikacja) i twardy miesięczny limit wydatków u dostawcy AI. Dane osobowe: minimalizacja, polityka prywatności z listą odbiorców danych, usunięcie konta i eksport danych.

## Etapy realizacji

1. Konto i ekipa, aktywności, terminy, deklaracje, kalendarz (rdzeń bez AI).
2. Strażnik terminów, potem Łowca pomysłów.
3. Jakość: audyt bezpieczeństwa i dostępności, pilotaż 4 ekip, pomiar kosztów.

Etapy 1–2 odpowiadają wariantom zakresu W0–W3 z [mvp-scoping.md](mvp-scoping.md) (136–200 h); który wariant trafia do oddania, zależy od wymagań prowadzącego (czy aplikacja musi mieć agenta AI). E-mail transakcyjny (potwierdzenie konta, reset hasła) jest w MVP; w fazie B są przypomnienia e-mail dla ekip.
4. Po pilotażu (faza B i C): pole tekstowe w Copilocie, eksport `.ics`, przypomnienia e-mail, pogoda i Plan B, rozliczenia „kto ile wydał" (tylko liczenie).

## Unikalna wartość (hipoteza, nie dowód)

Jedno miejsce na trzy pytania ekipy (co, kiedy, kto), pamięć ekipy (historia aktywności) i Copilot bez kont w narzędziach AI. **Uwaga:** analiza konkurencji pokazuje, że każdy z tych elementów oddzielnie jest już dostępny w innych aplikacjach ([competitor-audit.md](competitor-audit.md)). Przewaga, jeśli istnieje, leży w połączeniu i w polskim kontekście, a to wymaga sprawdzenia w rozmowach.

## Cel długofalowy

Aplikacja, której ekipa używa z nawyku, bo trzyma jej historię i rytuały („co pierwszy piątek miesiąca"). To dopiero hipoteza do sprawdzenia po pilotażu.

## [RISKS]

- Opis opiera się na założeniach autorki, a nie na rozmowach z użytkownikami.
- Zakres jest ambitny dla osoby początkującej (patrz [mvp-scoping.md](mvp-scoping.md)).

## Następny krok

`idea-generation` i `kill-the-idea` (zrobione w tym katalogu), potem rozmowy discovery. **Kluczowe pytanie:** kto poza Twoimi znajomymi założy pierwszą ekipę i dlaczego?
