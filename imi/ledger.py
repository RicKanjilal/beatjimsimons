"""Append-only experiment ledger (ledger/experiments.jsonl). One JSON object per run.
Never edit or delete rows: failed and negative experiments stay. Corrections are new rows
with `supersedes` set."""
from __future__ import annotations

import json
import subprocess
from datetime import datetime, timezone

from imi import config

REQUIRED = [
    "exp_id",        # e.g. "E03" from docs/EXPERIMENTS.md, plus variant suffix if any
    "hypothesis",    # one sentence, written BEFORE running
    "model",         # name + version / key hyper-parameters
    "datasets",      # list of registry names
    "features",      # list
    "instruments",   # list
    "horizon",       # e.g. "overnight", "1d", "5d"
    "train_period", "validation_period", "test_period",   # [start, end] strings; test may be None
    "n_variants_tried",  # how many configurations this result was selected from (for deflation)
    "metrics",       # dict: see imi.backtest.metrics - prediction + trading + CI + by-regime
    "baselines",     # dict name -> metrics, same period & costs
    "verdict",       # "rejected" | "inconclusive" | "candidate" | "promoted"
    "notes",         # why it worked / failed
]


def record(**row) -> dict:
    missing = [k for k in REQUIRED if k not in row]
    if missing:
        raise ValueError(f"ledger row missing {missing}")
    row["ts"] = datetime.now(timezone.utc).isoformat()
    try:
        row["git"] = subprocess.check_output(["git", "rev-parse", "--short", "HEAD"],
                                             cwd=config.REPO, text=True).strip()
    except Exception:
        row["git"] = None
    config.LEDGER_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(config.LEDGER_PATH, "a") as f:
        f.write(json.dumps(row, default=str) + "\n")
    return row


def read() -> list[dict]:
    if not config.LEDGER_PATH.exists():
        return []
    return [json.loads(l) for l in config.LEDGER_PATH.read_text().splitlines() if l.strip()]
