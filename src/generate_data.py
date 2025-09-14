# src/simulate.py
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import json
import time

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class SynthConfig:
    n_samples: int = 1000
    seed: int | None = None


def generate(cfg: SynthConfig) -> pd.DataFrame:
    """Pure generator used by both notebooks and CLI."""
    rng = np.random.default_rng(cfg.seed)

    X1 = rng.uniform(0.0, 100.0, size=cfg.n_samples)
    X2 = rng.uniform(0.0, 100.0, size=cfg.n_samples)
    x1n, x2n = X1 / 100.0, X2 / 100.0

    noise1 = rng.normal(0.0, 3.0 * (1.0 + 0.5 * x2n), size=cfg.n_samples)
    Y1 = 50 + 30 * np.sin(np.pi * x1n) + 20 * np.log1p(10 * x2n) + 10 * (x1n * x2n) + noise1

    noise2 = rng.normal(0.0, 2.0, size=cfg.n_samples)
    Y2 = 40 * (x1n - 0.5) ** 2 + 30 * (x2n - 0.2) ** 2 - 25 * np.cos(2 * np.pi * x1n * x2n) + noise2

    logits3 = -2 + 3 * (x1n - 0.5) + 2 * (x2n - 0.5) + 4 * (x1n * x2n - 0.25)
    p3 = 1 / (1 + np.exp(-logits3))
    Y3 = rng.binomial(1, p3, size=cfg.n_samples)

    r = np.sqrt((x1n - 0.5) ** 2 + (x2n - 0.5) ** 2)
    logits4 = -12 * (r - 0.35)
    p4 = 1 / (1 + np.exp(-logits4))
    Y4 = rng.binomial(1, p4, size=cfg.n_samples)

    return pd.DataFrame(
        {"X1": X1, "X2": X2, "Y1": Y1, "Y2": Y2, "Y3": Y3.astype(int), "Y4": Y4.astype(int)}
    )


def save(
    df: pd.DataFrame,
    out_dir: str | Path,
    stem: str = "synth",
    seed: int | None = None,
) -> Path:
    """
    Save to CSV and a small .meta.json for provenance.
    Returns the CSV path.
    """
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    csv_path = out_dir / f"{stem}.csv"
    meta_path = out_dir / f"{stem}.meta.json"

    df.to_csv(csv_path, index=False)
    meta = {
        "created_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "n_rows": int(len(df)),
        "columns": list(df.columns),
        "seed": seed,
        "generator": "src.simulate.generate",
    }
    meta_path.write_text(json.dumps(meta, indent=2))
    return csv_path
