venv:
	python -m venv .venv
	. .venv/bin/activate; pip install -r requirements.txt

unit: venv
	. .venv/bin/activate; pytest tests/unit

external: venv
	. .venv/bin/activate; pytest tests/external -m external
