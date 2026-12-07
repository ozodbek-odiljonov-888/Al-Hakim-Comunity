"""Independent educational text validation; no diagnosis or persistence."""
import unicodedata

def normalize_note(value: str) -> str:
    if not isinstance(value, str):
        raise TypeError("Matn talab qilinadi")
    if len(value) > 4000:
        raise ValueError("Matn juda uzun")
    value = unicodedata.normalize("NFC", value)
    if any(unicodedata.category(c) in {"Cc", "Cf"} and c not in "\n\t\r" for c in value):
        raise ValueError("Ruxsat etilmagan belgi")
    value = " ".join(value.split())
    if not value:
        raise ValueError("Matn bo‘sh")
    return value
