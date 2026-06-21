# GitHub Copilot Instructions - Projekt Mailer

## Cel
Ten dokument definiuje globalne standardy i konwencje dla projektu Mailer — używaj go jako źródła prawdy przy tworzeniu kodu, testów i PR-ów.

## 1. Python i zależności
- Wersja Pythona: 3.9+ (preferowana 3.10/3.11). Utrzymuj `pyproject.toml` lub `requirements.txt` aktualne.
- Formatowanie i linting: `black` + `isort` + `flake8`.
- Typowanie: `mypy` — type hints obowiązkowe dla nowych modułów i publicznych API.
- Zarządzanie zależnościami: `pip-tools` (optional) lub `poetry` — jedno źródło prawdy.

## 2. Style i konwencje kodu
- Stosuj PEP 8. `black` formatuje kod automatycznie.
- Maksymalna długość pliku modułu: 500 linii (przy dłuższych — rozbij na podmoduły).
- Maksymalna długość funkcji: ~50 linii; klasy powinny realizować pojedynczą odpowiedzialność.
- Nazewnictwo:
	- Moduły i pakiety: `snake_case` (np. `mailer/sender.py`).
	- Funkcje i zmienne: `snake_case`.
	- Klasy: `PascalCase`.
	- Stałe: `UPPER_SNAKE_CASE`.
	- Testy: `test_<module>__<behavior>.py` lub `test_<function>.py`.
- Dokumentacja: docstringi w formacie Google lub NumPy; publiczne funkcje i klasy mają opis i typy.

## 3. Konwencje dla komponentów
- `mailer/` — logika biznesowa
	- Oddziel logikę wysyłania, formatowania i kolejkowania wiadomości.
	- Interfejsy do transportów (SMTP, API) jako abstrakcje/adaptery.
	- Nie zawieraj konfiguracji środowiskowej — czytaj z `config` lub env vars.

- `templates/` — Flask HTML
	- Używaj Jinja2 z bezpiecznymi filtrami — escape HTML tam, gdzie wymagane.
	- Trzymaj komponenty UI jako małe, wielokrotnego użytku partials.
	- Testy renderowania cząstkowego (snapshots/whitelisting) dla krytycznych szablonów.

- `static/` — CSS/JavaScript
	- Mały vanilla JS lub skompilowany bundler (esbuild/webpack) jeśli potrzebne.
	- Stosuj SCSS/utility-first tylko za uzasadnioną potrzebą; minimalizuj zależności.
	- Umieszczaj statyczne zasoby w `static/` i wersjonuj przy wdrożeniu.

- `tests/` — pytest
	- Testy jednostkowe i integracyjne z `pytest`.
	- Cel: 80% coverage minimalnie; krytyczne ścieżki 100%.
	- Używaj `pytest-cov` i `tox`/CI do uruchamiania testów.
	- Mockuj zewnętrzne systemy (SMTP, bazy danych, zewn. API) — nie wysyłaj prawdziwych maili w testach.

## 4. Wymagania testowania
- Każda nowa funkcja/feature ma odpowiadające testy.
- Unit tests: szybkie, deterministyczne.
- Integration tests: używaj ephemeral fixtures i sqlite/postgres w kontenerze CI.
- Używaj fixtures do przygotowania danych i `freezegun` do kontroli czasu kiedy potrzeba.

## 5. Bezpieczeństwo
- Nigdy nie commituj secrets/credentials do repozytorium.
- Używaj zmiennych środowiskowych (`ENV`) do przechowywania kluczy i haseł; do lokalnego rozwoju `python-dotenv` tylko w .env ignorowanym przez VCS.
- Walidacja wejścia: sprawdzaj poprawność adresów email, długości pól i typów danych.
- Unikaj wstrzyknięć (SQL/OS/Template) — używaj parametrów zapytań i bezpiecznych filtrów w szablonach.
- Logowanie: nie loguj pełnych treści wiadomości ani secrets.
- Skanowanie zależności: uruchamiaj SCA w CI (Dependabot, safety, GitHub Advanced Security).

## 6. Obsługa błędów i logowanie
- Używaj spójnego mechanizmu logowania (`structlog` lub `logging` z JSON formatterem dla produkcji).
- Wyjątki:
	- Rzucaj specyficzne wyjątki domenowe (`MailerError`, `TemplateRenderError`).
	- Nie używaj ogólnych `except: pass`.
- Retry i backoff: implementuj retry z ograniczeniem i backoffem dla zewnętrznych transportów.
- Monitoring: integracja z Sentry/Prometheus dla błędów i metryk.

## 7. Git i procesy PR
- Commity: stosuj Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`).
- Nazwy branchy: `feature/xxx`, `bugfix/xxx`, `hotfix/xxx`, `docs/xxx`.
- PR: opis + link do issue + kroki reprodukcji + zmiany w testach. PRy muszą przechodzić CI i testy.
- Review: co najmniej jeden approver dla zmian krytycznych.

## 8. Konwencje commitów i wersjonowanie
- SemVer dla release'ów: `MAJOR.MINOR.PATCH`.
- Changelog generowany automatycznie z commitów (np. `semantic-release` lub ręczny `CHANGELOG.md`).

## 9. CI / CD
- CI: uruchamiaj lint, type-check, testy i security scan.
- CD: automatyczne deploye po merge na `main`/`production` lub manualne dla krytycznych release'ów.

## 10. Dodatkowe wskazówki
- Maile: przechowuj szablony i teksty w jednym miejscu, tłumaczenia w plikach i18n.
- Konfiguracja: centralny `config` moduł ładowany z env vars i wspierający override z plików konfiguracyjnych.
- Dokumentacja: aktualizuj README i docstringi przy każdym API/zmianie behawioru.

---
Plik ten ma być punktem odniesienia dla contributorów — zmiany w standardach wymagają dyskusji i PR-a.

