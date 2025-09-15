# ml-eng-practice-01

> **Under construction.** I’m posting ~1 notebook → `.py` demo every 2–3 days and expect to chip away at this over ~1–2 weeks.

This repo is a teaching-by-doing example for researchers who want to move from **notebook‑based workflows** to **Python modules + a simple CLI**. Each step starts in a Jupyter notebook (for clarity) and then “graduates” into importable, testable `.py` code you can run from the command line.

---

## Who this is for (and why it might help)

- **Academic ML researchers.** You may not need full “productionization,” but you might want to turn a research notebook into a small, reusable script or CLI. This repo shows the next step forward and the patterns to copy.
- **Industry data scientists.** If you’ve been deep in a long EDA/data‑prep phase, some engineering muscles (packaging, CLIs, tests) can get rusty. Think of this as a friendly refresher with small, focused steps.
- **Myself (in a way).** It's always good to review the basics & build better habits. There are also some more complex data examples (stay tuned) that I'd like to figure out, and this is the baseline.

Plenty of learning topics are ahead (e.g., containerization), but the core focus here is to build confidence with the hand‑off from **notebook → module → CLI**.

---

## Repository layout (evolving)

```
ml-eng-practice-01/
├── notebooks/                # exploration first; cleared on commit
│   ├── 00_generate_data.ipynb
│   ├── 01_eda.ipynb
│   ├── 02_feature_eng.ipynb
│   ├── 03_model_baseline_cv.ipynb
│   ├── 04_error_analysis.ipynb
│   └── 05_inference_pipeline_proto.ipynb
├── src/                      # promoted, importable code
│   ├── generate_data.py      # data generator (from 00_*)
│   ├── data.py               # load/clean/split
│   ├── features.py           # feature engineering
│   ├── model.py              # train/evaluate/predict/save
│   └── __init__.py
├── data/                     # local data “lake”
│   ├── raw/
│   ├── interim/
│   └── processed/
├── configs/                  # TBD if we want this: tiny YAMLs for reproducibility
│   ├── synth.yaml            # generator params
│   └── default.yaml          # train/eval params
├── main.py                   # CLI entrypoint
├── requirements.txt
├── requirements-dev.txt
├── environment.yml
├── .gitignore
├── LICENSE
└── README.md
```

**Note on figures & Git hygiene.** Notebooks are cleared before commit; plots are saved and embedded via Markdown so diffs stay readable.

---

## Quickstart

Requirements: Python 3.10+

```bash
# 1) Create an environment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 2) Generate synthetic data (CSV under data/raw)
python main.py generate-data --n-samples 2000 --seed 42 --out data/raw

# 3) Prepare / train / evaluate (commands will be added as they land)
python main.py prepare --in data/raw --out data/processed
python main.py train --config configs/default.yaml
python main.py evaluate --config configs/default.yaml
python main.py predict --in data/raw/sample.csv --out predictions.csv
```

All CLI commands are thin wrappers around functions defined in `src/`. The same functions are used from the notebooks during prototyping.

---

## What each notebook demonstrates (and where the code “graduates”)

| Notebook | Focus | Graduates to |
|---|---|---|
| `00_generate_data.ipynb` | Reproducible synthetic data with seeds, minimal metadata | `src/generate_data.py` |
| `01_eda.ipynb` | Sanity checks, shapes, missingness, quick visuals | docstrings & comments in `src/data.py` |
| `02_feature_eng.ipynb` | Candidate features, keep/drop rationale | `src/features.py` |
| `03_model_baseline_cv.ipynb` | Baselines, K‑fold/stratified CV, metrics | `src/model.py` (train/evaluate) |
| `04_error_analysis.ipynb` | Residuals, confusion matrix, slice metrics, leakage checks | `src/model.py` helpers (or `reports/`) |
| `05_inference_pipeline_proto.ipynb` | End‑to‑end predict parity raw→clean→features→predict | `src/model.py` (predict) + `main.py` CLI |

---

## Guiding principles

- **Determinism first.** A single `seed` controls randomness. Generators can emit a small `*.meta.json` (seed, n_rows, created_at) alongside artifacts.
- **Pure functions.** Modules expose small, typed functions with no hidden global state and no hard‑coded paths.
- **Parity between notebook and `.py`.** The notebook is for thinking and showing. The `.py` is for reuse, tests, CI, and CLIs.
- **Tiny steps.** Each commit adds one clear concept so you can follow (or copy) the pattern.

---

## Roadmap (subject to change)

I’m adding a small notebook‑to‑module demo every 2–3 days for ~1–2 weeks. After the core pieces land, future topics may split into **separate repos** so each one introduces only a single new skill. (Yes, that means repetition—on purpose—so you can take the previous repo, try to build the next step yourself, then compare.)

**Potential topics:**
- Containerization with **Docker** (build a minimal image for the CLI)
- Packaging & distribution (editable installs, `pyproject.toml`)
- Configuration patterns (plain YAML vs. Hydra or Pydantic Settings)
- Logging (`logging` basics, structured logs)
- Linting/formatting (**ruff**, **black**) and **pre-commit** hooks
- Type checking (**mypy** / **pyright**)
- Testing with **pytest** (including temp data fixtures)
- Simple CI with **GitHub Actions**
- Data & experiment tracking (DVC or MLflow, light touch)
- Serving a trained model with a tiny **FastAPI** app

If you have strong opinions or requests, open an issue and I’ll prioritize accordingly.

---

## FAQ

**Why keep notebooks if the goal is `.py`?**  
Notebooks are great for exploration and teaching. The trick is to promote the final logic into importable functions so you get the best of both worlds.

**Why not make each step a branch instead of a new repo?**  
Branches work too, but separate repos make each step self‑contained with a single new concept. It lowers the cognitive load for learners who want to focus on one idea at a time.

---

## License

TBD. (Assume a permissive license such as MIT unless noted otherwise.)

