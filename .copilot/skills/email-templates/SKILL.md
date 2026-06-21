# Email Templates Skill

## Cel umiejętności
Skill `email-templates` dostarcza wytyczne, wzorce i przykłady dla tworzenia, dziedziczenia i testowania szablonów wiadomości e-mail w projekcie Mailer. Obejmuje zarówno szablony HTML, jak i tekstowe (plain-text), pokazuje konwencje zmiennych, bezpieczne wstawianie treści oraz gotowe przykłady (Welcome, Confirmation, Newsletter). Skupia się na ponownym użyciu fragmentów (partials), czystym API do renderowania i strategiach testowania.

## Główne zagadnienia

- Template inheritance: promujemy architekturę z bazowym szablonem (`base.html`) zawierającym wspólne nagłówki, stopki i style. Dziecięce szablony używają `{% extends 'base.html' %}` i deklarują bloki (`{% block content %}{% endblock %}`) by wstrzykiwać treść specyficzną dla komunikatu.

- Variable substitution: zmienne muszą być jawnie przekazywane do rendererów. Unikaj wstrzykiwania surowych stringów — stosuj filtrowanie i konwersję typów. Preferujemy nazwy zmiennych w `snake_case`, a w docstringach opisujemy wymagane klucze i typy.

- HTML / Plain text templates: każdy mail powinien mieć odpowiednik plain-text. Generuj plain-text przez prostą translację lub dedykowane partials, aby zapewnić czytelność w klientach, które nie renderują HTML. Szablony HTML muszą używać bezpiecznych filtrów Jinja2 (np. `|e`) tam, gdzie wstawiana jest zawartość użytkownika.

- Template testing: testy powinny sprawdzać:
  - poprawne renderowanie (bez błędów template syntax),
  - obecność kluczowych fragmentów (subject, CTA link),
  - poprawne podstawienie zmiennych i ich formatowanie,
  - bezpieczeństwo (brak nieoczekiwanych tagów/JS jeśli treść pochodzi od użytkownika).
  Używamy `pytest` z fixturem, który renderuje szablon z przykładowymi danymi i asercjami wobec wynikowego stringa (możliwie z parserem HTML do walidacji struktury).

## Przykładowe wzorce

1) Welcome (HTML + plain)

HTML partial: `templates/emails/welcome.html`

Variables: `user_name`, `activation_link`, `support_email`

2) Confirmation

Opis: krótkie, jednozadaniowe potwierdzenie z linkiem akcji. Zawiera microcopy i fallback link jako plain-text.

3) Newsletter

Opis: większy, modularny szablon używający partials dla sekcji artykułów, CTA i stopki.

## Praktyczne wskazówki

- Waliduj wszystkie zmienne przed przekazaniem do renderera — brakujące klucze powinny zgłaszać `TemplateRenderError`.
- Trzymaj logikę poza szablonami — jedynie formatowanie i prezentacja w templatach.
- Używaj partials dla powtarzalnych fragmentów (header/footer/buttons).
- Lokalizacja (i18n): zachowuj tłumaczenia w osobnych plikach i przekazuj do szablonu klucz `locale`.

## Test Examples (snippet)

```python
def test_welcome_renders(template_env):
    ctx = {"user_name": "Alicja", "activation_link": "https://..."}
    out = template_env.render('emails/welcome.html', **ctx)
    assert 'Witaj Alicja' in out
    assert 'activation_link' not in out  # link should be rendered, not raw key
```

---
Skill ma pomagać deweloperom tworzyć spójne, bezpieczne i testowalne szablony email. W przypadku pytań lub potrzeby nowych przykładów — rozszerz dokumentację o konkretne partials i testy integracyjne.
