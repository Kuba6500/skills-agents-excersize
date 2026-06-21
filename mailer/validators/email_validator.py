import re
from typing import Pattern


class EmailValidator:
    """Prosty walidator adresów email oparty na uproszczonym wzorcu RFC 5322.

    Używaj tej klasy do walidacji formatu adresów email przed dalszym przetwarzaniem.
    """

    PATTERN: Pattern[str] = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")

    @staticmethod
    def validate(email: str) -> bool:
        if not email or not isinstance(email, str):
            return False
        return bool(EmailValidator.PATTERN.match(email.strip()))


__all__ = ["EmailValidator"]
