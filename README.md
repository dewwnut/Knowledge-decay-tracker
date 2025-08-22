# Knowledge Decay Tracker (KDT)

**Track the “half-life” of technical answers on Stack Overflow — how quickly they become outdated.**

---

## Overview

Knowledge Decay Tracker (KDT) fetches recent Stack Overflow answers for a specific tag, analyzes answer quality, and visualizes potential knowledge decay with an interactive dashboard.  

Key features:

- Fetch and process Stack Overflow answers by tag
- Compute knowledge decay metrics
- Explore data with Jupyter notebooks
- Interactive dashboard with Streamlit and Plotly
- Optional ML-based decay prediction
  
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

### 6) Run the dashboard
```bash
streamlit run app.py
```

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

Author

Nada Badran
