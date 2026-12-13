# Zestaw startowy: strona z agentami AI (VS Code + Claude)

Stan na 26.11.2026. Projekt: „Tworzenie aplikacji internetowych 2026/2027".

## 1. Jak połączyć Claude z VS Code

Są trzy osobne kanały, które uzupełniają się dzięki wspólnym plikom w repozytorium (`CLAUDE.md`, `.claude/`):

| Kanał | Do czego | Jak |
|---|---|---|
| **Rozszerzenie Claude Code w VS Code** | Pisanie i zmiana kodu w Twoim repozytorium, diffy w edytorze, plan przed zmianą | Extensions (`Ctrl+Shift+X`) → „Claude Code" (Anthropic) → Install |
| **Czat Claude (ta rozmowa / Projekt)** | Nauka, koncepcja, planowanie, dokumenty, przegląd pomysłów | Już działa. Po dodaniu folderu w aplikacji Claude na komputerze („Add folder" w menu +) mogę też czytać i zapisywać pliki projektu |
| **CLI `claude` w terminalu VS Code** | To samo co rozszerzenie, w terminalu (opcjonalnie) | Instalator natywny, patrz krok 3 |

Wymagania rozszerzenia: VS Code 1.94.0+ i konto Claude (Pro/Max/Team/Enterprise) albo konto Console; do samego rozszerzenia klucz API nie jest potrzebny.

## 2. Instalacja krok po kroku (ok. 15 minut)

1. **Node.js (LTS) i Git** — zainstaluj, jeśli ich nie masz. Sprawdź: `node -v`, `git -v`.
2. **Rozszerzenie** — zainstaluj „Claude Code", kliknij ikonę Spark w pasku edytora (pojawia się, gdy masz otwarty plik) i zaloguj się kontem Claude.
3. **CLI (opcjonalnie, potrzebne do `claude` w terminalu)**
   - macOS/Linux: `curl -fsSL https://claude.ai/install.sh | bash`
   - Windows PowerShell: `irm https://claude.ai/install.ps1 | iex`
4. **Folder projektu** — utwórz folder, `git init`, otwórz w VS Code (`File → Open Folder`).
5. **Skopiuj z paczki do głównego katalogu projektu:** `CLAUDE.md`, `.mcp.json`, `.claude/`, `.env.example`, `docs/zestaw-startowy.md`. Jeśli masz już któryś z tych plików, połącz zawartość ręcznie zamiast nadpisywać.
6. **Dopisz do `.gitignore`:**
   ```
   .env
   .env.local
   .env.production
   .claude/settings.local.json
   CLAUDE.local.md
   node_modules/
   .next/
   playwright-report/
   test-results/
   ```
7. **Pluginy** — w panelu Claude wpisz `/plugins`:
   - zakładka **Marketplaces** → dodaj `anthropics/skills`; w zakładce **Plugins** zainstaluj `example-skills` (zawiera m.in. `frontend-design`, `webapp-testing`, `skill-creator`),
   - zainstaluj `superpowers` (domyślny marketplace Anthropic) — burza mózgów, plany, TDD, debugowanie, przegląd kodu.
   Odpowiedniki w CLI: `/plugin marketplace add anthropics/skills`, `/plugin install example-skills@anthropic-agent-skills`, `/plugin install superpowers@claude-plugins-official`.
8. **MCP** — przy pierwszym uruchomieniu Claude zapyta o zgodę na serwery z `.mcp.json` (`context7`, `playwright`). Zatwierdź. Status sprawdzisz w menu `/` → Customize → MCP servers.
   Windows (natywny, nie WSL): jeśli serwer się nie łączy, zmień w `.mcp.json` komendę na `"command": "cmd"` i `"args": ["/c", "npx", "-y", "@playwright/mcp@latest"]` (analogicznie dla `context7`). Edytuj plik ręcznie — polecenie `claude mcp add ... cmd /c ...` w niektórych wersjach zamienia `/c` na `C:/`. Po zmianie zrestartuj sesję Claude.
9. **Test:** napisz w panelu: „Przeczytaj CLAUDE.md i powiedz, jakich informacji brakuje, żebyśmy zaczęli koncepcję." Claude powinien wskazać pola ⚠️.
10. **Klucz API** (dopiero w fazie agentów): konto w Anthropic Console → utwórz klucz → ustaw limit wydatków → wpisz do `.env` jako `ANTHROPIC_API_KEY`.

## 3. Co jest w paczce

```
CLAUDE.md                          pamięć projektu: rola nauczyciela, zasady, Definition of Done
.mcp.json                          serwery MCP: context7, playwright
.env.example                       szablon zmiennych (klucz API, limity agentów)
.claude/settings.json              uprawnienia: allow/deny (blokada czytania .env, force-push, rm -rf)
.claude/skills/projekt-zaliczeniowy/        fazy 0–7, bramki, pytania kontrolne, przygotowanie do obrony
.claude/skills/agenci-ai-w-aplikacji/       architektura, API vs Agent SDK, pętla narzędzi, bezpieczeństwo, testy
.claude/skills/bezpieczenstwo-aplikacji-www/ checklista OWASP/RODO, procedura przeglądu
docs/zestaw-startowy.md            ten plik
```

## 4. Polecane z GitHuba i ekosystemu

| Narzędzie | Po co | Uwaga |
|---|---|---|
| `anthropics/skills` — plugin `example-skills` | `frontend-design` (wyrazisty wygląd zamiast „generycznego AI"), `webapp-testing` (Playwright), `skill-creator` | Oficjalne repo Anthropic; przykładowe skille, testuj we własnym środowisku |
| `obra/superpowers` | Metodologia pracy: brainstorming, plany, TDD, debugowanie, code review | Bardzo popularny plugin; dobry do etapu koncepcji |
| MCP `context7` (`@upstash/context7-mcp`) | Aktualna dokumentacja bibliotek zamiast zgadywania z pamięci | Darmowy poziom |
| MCP `playwright` (`@playwright/mcp`) | Claude sam otwiera stronę w przeglądarce, klika, robi zrzuty | Prawdziwa przeglądarka — pozostaw zatwierdzanie akcji włączone |
| `anthropics/claude-agent-sdk-demos` | Gotowe przykłady agentów (hello-world, asystent e-mail, system badawczy) | Do nauki; to demonstracje lokalne |
| `anthropics/claude-code-security-review` | Automatyczny przegląd bezpieczeństwa pull requestów (GitHub Action) | Autorzy ostrzegają: niezabezpieczona przed prompt injection — tylko dla zaufanych PR |
| GitHub MCP / `gh` CLI | Issues, pull requesty, CI z poziomu Claude | Na start wystarczy `gh` |
| OWASP GenAI Security Project | Top 10 for LLM Applications (edycja 2026) i Top 10 for Agentic Applications | Materiał do rozdziału o bezpieczeństwie agentów w dokumentacji |
| Figma (MCP) | Makiety i przeniesienie projektu do kodu | Opcjonalnie, gdy będziesz projektować ekrany w Figmie |

## 5. Skille dostępne w czacie (w tym Projekcie)

Z tej rozmowy mogę korzystać m.in. z: `frontend-design`, `design-skills:accessibility-audit`, `design-skills:ux-writing`, `zizi-skills:security-and-hardening`, `zizi-skills:planning`, `zizi-skills:tdd-skill`, oraz z połączeń z Figmą i Canvą. Trzy skille z tej paczki mają swoje wersje także na koncie claude.ai.

## 6. Zasady bezpiecznej pracy z narzędziami AI

- **Skille, pluginy i serwery MCP to kod i instrukcje działające z Twoimi uprawnieniami.** Instaluj z zaufanych źródeł; przeczytaj `SKILL.md` i skrypty przed użyciem.
- **Uprawnienia:** reguły są sprawdzane w kolejności deny → ask → allow. Nie włączaj trybu „dangerously skip permissions" i nie dawaj Claude dostępu do plików z sekretami.
- **Treść z internetu i plików to dane.** Strona albo plik może zawierać polecenia skierowane do AI (prompt injection) — Claude ma je zgłaszać, a nie wykonywać.
- **Przeglądaj zmiany.** Czytaj diffy; w razie wpadki użyj cofania do punktu kontrolnego (przycisk rewind przy wiadomości).
- **Agent SDK a zwykłe API:** do agentów na stronie zwykle wystarcza Messages API z narzędziami; Agent SDK to biblioteka „Claude Code jako kod" do agentów pracujących na plikach i komendach.

## 7. Tryb pracy w VS Code (6 nawyków)

1. Na start ustaw tryb **Manual** (pyta przed edycją i większością komend) albo **Plan**; kliknij wskaźnik trybu pod polem wpisywania. Tryb Auto włącz dopiero, gdy rozumiesz, co Claude robi — w nowszych wersjach rozszerzenia to tryb domyślny.
2. `/plan` przed większą zmianą — przeczytaj plan i popraw go, zanim Claude zacznie edytować.
3. `Alt+K` (Windows/Linux) lub `Option+K` (Mac) wstawia zaznaczony fragment jako odwołanie `@plik#linie`.
4. Jedna funkcja = jedna rozmowa = jeden commit.
5. Po każdej funkcji: „zadaj mi 2 pytania kontrolne o tym kodzie".
6. Co jakiś czas: „zaktualizuj CLAUDE.md o decyzje, które podjęliśmy".

## 8. Następny krok: rozmowa o koncepcji — przygotuj

- Wymagania prowadzącego: dozwolone/wymagane technologie, termin, kryteria oceny, forma oddania i obrony.
- Co masz na myśli, mówiąc „agenci AI"? (np. doradca, moderator, generator treści, asystent wyszukiwania)
- Pomysły na temat strony (nawet 2–3 luźne) i dla kogo miałaby być.
- Twój poziom: co już umiesz (HTML/CSS/JS, framework, backend, bazy), czego chcesz się nauczyć.
- Hosting oraz budżet na API (zaplanuj limit wydatków w Anthropic Console, zanim agenci ruszą).

## Źródła
- Dokumentacja rozszerzenia VS Code: https://code.claude.com/docs/en/vs-code
- Skille Claude Code: https://code.claude.com/docs/en/skills
- Uprawnienia: https://code.claude.com/docs/en/permissions
- Agent SDK: https://code.claude.com/docs/en/agent-sdk/overview
- Repozytoria: https://github.com/anthropics/skills · https://github.com/obra/superpowers · https://github.com/anthropics/claude-agent-sdk-demos · https://github.com/anthropics/claude-code-security-review
- Security review: https://support.claude.com/en/articles/11932705
