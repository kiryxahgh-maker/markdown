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
    """Задание 3, вариант 9: преобразование Markdown-разметки."""

import sys


def bold(s: str) -> str:
    """Преобразовать **текст** в <strong>текст</strong>."""
    if not isinstance(s, str):
        raise TypeError("аргумент должен быть строкой")
    if len(s) >= 4 and s.startswith("**") and s.endswith("**"):
        return f"<strong>{s[2:-2]}</strong>"
    return s


def itallic(s: str) -> str:
    """Преобразовать *текст* в <em>текст</em>."""
    if not isinstance(s, str):
        raise TypeError("аргумент должен быть строкой")
    if len(s) >= 2 and s.startswith("*") and s.endswith("*"):
        return f"<em>{s[1:-1]}</em>"
    return s


if __name__ == "__main__":
    print(bold("**bold text**"))
    print(itallic("*italic text*"))
    """Задание 3, вариант 9: преобразование Markdown-разметки."""

import sys


def bold(s: str) -> str:
    """Преобразовать **текст** в <strong>текст</strong>."""
    if not isinstance(s, str):
        raise TypeError("аргумент должен быть строкой")
    if len(s) >= 4 and s.startswith("**") and s.endswith("**"):
        return f"<strong>{s[2:-2]}</strong>"
    return s


def itallic(s: str) -> str:
    """Преобразовать *текст* в <em>текст</em>."""
    if not isinstance(s, str):
        raise TypeError("аргумент должен быть строкой")
    if len(s) >= 2 and s.startswith("*") and s.endswith("*"):
        return f"<em>{s[1:-1]}</em>"
    return s


def process(raw: str) -> tuple[str, str]:
    """Применить обе функции к строке."""
    try:
        return bold(raw), itallic(raw)
    except TypeError as exc:
        print(f"Ошибка: {exc}")
        return raw, raw


def main() -> None:
    """Цикл ввода с проверкой и выходом по q/exit."""
    print("Вариант 9 «Про Markdown». Выход: q или exit.")
    while True:
        raw = input("\nВведите строку (q — выход): ").strip()
        if raw.lower() in ("q", "exit", "quit", "выход"):
            print("Завершение программы.")
            break
        if not raw:
            print("Ошибка: строка пуста.")
            continue
        bold_res, itallic_res = process(raw)
        print(f"bold   : {bold_res}")
        print(f"itallic: {itallic_res}")


if __name__ == "__main__":
    sys.exit(main())