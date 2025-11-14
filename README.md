# Petstore Live Demo — `/pet/{petId}` (form update)

**What this shows**
- Selecting a public API (Swagger Petstore v2)
- Implementing a tiny Python wrapper
- Testing strategy: **mocked first**, then **live** E2E
- Clear separation so CI stays deterministic

## Quick start
```bash
python -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
pytest tests/unit -q                # fast, mocked
pytest tests/external -q -m external  # hits the real Petstore

---

From this website: https://petstore.swagger.io#/pet/updatePetWithForm

this is a basis for me to do more live coding challenges of testing around APIs

