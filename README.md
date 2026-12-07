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
