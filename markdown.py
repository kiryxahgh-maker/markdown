"""Задание 3, вариант 9: преобразование Markdown-разметки."""

import sys


def bold(s: str) -> str:
    """Преобразовать **текст** в <strong>текст</strong>."""
    if not isinstance(s, str):
        raise TypeError("аргумент должен быть строкой")
    if len(s) >= 4 and s.startswith("**") and s.endswith("**"):
        return f"<strong>{s[2:-2]}</strong>"
    return s


if __name__ == "__main__":
    print(bold("**bold text**"))