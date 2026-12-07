# AL-Hakim Community

Independent MIT-licensed Uzbek-language educational health text utilities. The initial Python module validates and normalizes journal text without network access, persistence or external dependencies. It does not diagnose, interpret symptoms or anonymize text. Use synthetic data only.

## Quick start
Python 3.10+; from repository root:
```python
from src.uz_health_text import normalize_note
print(normalize_note('  Bugun sayr qildim. '))
```
Run tests: `python -m unittest discover -s tests -v`.

## O‘zbekcha
Matnni tekshirish va ortiqcha bo‘shliqlarni tozalash uchun o‘quv kutubxonasi. Klinik foydalanish uchun tasdiqlanmagan.

See SECURITY.md, PRIVACY.md and CONTRIBUTING.md. Early prototype; adoption metrics are not yet established.

## Structured journal utilities
```python
from datetime import date
from src.journal import Note, export_notes, import_notes
note = Note(date(2026, 1, 1), 'activity', 'Bugun sayr qildim.')
assert import_notes(export_notes([note])) == [note]
```
Categories: activity, sleep, nutrition, general. Maximum 100 records per exchange and 4,000 characters per input note. JSON is plaintext; use synthetic data only. See docs/THREAT_MODEL.md. No clinical validation or adoption claims.

## Installation (v1.0 release candidate)
From a checked-out repository: `python -m pip install .`. Public API: `from al_hakim_community import Note, normalize_note, import_notes, export_notes`. Not published on PyPI. No runtime dependencies. Package build uses setuptools.
