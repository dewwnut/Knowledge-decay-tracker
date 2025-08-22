# Convenience commands

.PHONY: setup fetch-sample

setup:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt

# Fetch 30 days of pandas answers as a quick smoke test
fetch-sample:
	python scripts/fetch_answers.py --tag pandas --days 30 --out data/raw/pandas_30d.jsonl
