import json
from collections.abc import Callable
from typing import Any


def to_csv(rows: list[dict[str, Any]]) -> str:
    """Format student rows as a CSV string."""
    lines = ["id,name,percentage"]
    for row in rows:
        lines.append(f"{row['id']},{row['name']},{row['percentage']}")
    return "\n".join(lines) + "\n"


def to_json(rows: list[dict[str, Any]]) -> str:
    """Format student rows as a pretty-printed JSON string."""
    return json.dumps(rows, indent=2) + "\n"


def to_text(rows: list[dict[str, Any]]) -> str:
    """Format student rows as plain-text lines."""
    lines = [f"{row['id']} {row['name']} {row['percentage']}" for row in rows]
    return "\n".join(lines) + "\n"


FORMATTERS: dict[str, Callable[[list[dict[str, Any]]], str]] = {
    "csv": to_csv,
    "json": to_json,
    "text": to_text,
}


def render(rows: list[dict[str, Any]], fmt: str) -> str:
    """Render student rows using the registered formatter for fmt."""
    formatter = FORMATTERS.get(fmt)
    if formatter is None:
        raise ValueError(f"unknown format: {fmt}")
    return formatter(rows)


def write_file(path: str, text: str) -> None:
    """Write rendered report text to a UTF-8 file."""
    with open(path, "w", encoding="utf8") as f:
        f.write(text)


def export_report(
    rows: list[dict[str, Any]],
    fmt: str,
    path: str,
    write: Callable[[str, str], None] = write_file,
) -> None:
    """Export student report rows using the injected writer function."""
    write(path, render(rows, fmt))
