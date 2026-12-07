"""Synthetic educational journal records; no clinical interpretation."""
from dataclasses import dataclass
from datetime import date
import json
from src.uz_health_text import normalize_note

CATEGORIES = frozenset({"activity", "sleep", "nutrition", "general"})

@dataclass(frozen=True)
class Note:
    day: date
    category: str
    text: str

    def __post_init__(self):
        if type(self.day) is not date:
            raise TypeError("Expected date")
        if not isinstance(self.category, str) or self.category not in CATEGORIES:
            raise ValueError("Unknown category")
        object.__setattr__(self, "text", normalize_note(self.text))

def export_notes(notes):
    rows = []
    for note in notes:
        if len(rows) >= 100:
            raise ValueError("Too many notes")
        if not isinstance(note, Note):
            raise TypeError("Expected Note")
        rows.append({"day": note.day.isoformat(), "category": note.category, "text": note.text})
    return json.dumps(rows, ensure_ascii=False, separators=(",", ":"))

def import_notes(payload):
    if not isinstance(payload, str):
        raise TypeError("Expected JSON text")
    if len(payload) > 500000:
        raise ValueError("Payload too large")
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError("Duplicate key")
            result[key] = value
        return result
    try:
        rows = json.loads(payload, object_pairs_hook=unique)
    except RecursionError as exc:
        raise ValueError("Excessive nesting") from exc
    if not isinstance(rows, list) or len(rows) > 100:
        raise ValueError("Invalid note list")
    result = []
    for row in rows:
        if not isinstance(row, dict) or set(row) != {"day", "category", "text"}:
            raise ValueError("Invalid fields")
        if not isinstance(row["day"], str):
            raise ValueError("Invalid date")
        day = date.fromisoformat(row["day"])
        if day.isoformat() != row["day"]:
            raise ValueError("Expected ISO date")
        result.append(Note(day, row["category"], row["text"]))
    return result
