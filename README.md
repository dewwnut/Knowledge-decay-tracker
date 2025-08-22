# Knowledge Decay Tracker (KDT)

Measure the “half‑life” of technical answers (starting with Stack Overflow) —
how quickly they become obsolete — using survival analysis.

## What you can do right now (MVP)
1) **Fetch Stack Overflow answers** for a tag (e.g., `pandas`) and save raw JSON/CSV.
2) **Explore data** in `notebooks/01_fetch_stackoverflow.ipynb`.
3) (Next) Label obsolescence events and train survival models.

---

## Quickstart (VS Code friendly)

### 0) Prereqs
- Python 3.10+
- VS Code with the **Python** and **Jupyter** extensions
- (Optional) A Stack Exchange API key

### 1) Create and activate a virtual env
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
```

### 2) Install dependencies
```bash
pip install -r requirements.txt
```

### 3) Configure environment
Copy `.env.example` to `.env` and fill in values as needed:
```
STACKEXCHANGE_KEY=              # optional but recommended
STACKEXCHANGE_SITE=stackoverflow
```

### 4) Fetch some data (sample: last 365 days of pandas answers)
```bash
python scripts/fetch_answers.py --tag pandas --days 365 --out data/raw/pandas_answers.jsonl
```

### 5) Open the notebook in VS Code
- Open `notebooks/01_fetch_stackoverflow.ipynb`
- Run the cells to load what you just downloaded into a DataFrame and explore.

> Tip: If you get rate-limited, add a `--sleep 0.5` or provide an API key in `.env`.

---

## Project layout
```
knowledge-decay-tracker/
├─ data/
│  ├─ raw/          # unmodified API dumps (JSONL)
│  └─ processed/    # cleaned tables (CSV/Parquet)
├─ notebooks/       # Jupyter notebooks for EDA and modeling
├─ scripts/         # CLI utilities (fetching, labeling, etc.)
├─ src/kdt/         # Python package (clients, features, models)
├─ tests/           # unit tests
├─ .env.example
├─ .gitignore
├─ Makefile
├─ requirements.txt
└─ README.md
```

---

## Next steps (high level)
- **Labeling v1:** detect obsolescence signals from comments/edits (regex + heuristics).
- **Survival baseline:** Kaplan–Meier per tag; compute half‑life + confidence intervals.
- **Dashboard:** Streamlit to visualize survival curves and at-risk answers.
- **API:** FastAPI endpoints for tag half-life and answer staleness scores.

See the project blueprint for detailed milestones.
