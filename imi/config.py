"""Project-wide constants. Changing anything here is a methodology change: record it in docs/ and the ledger."""
import os
from pathlib import Path

import pandas as pd

REPO = Path(__file__).resolve().parent.parent
IMI_HOME = Path(os.environ.get("IMI_HOME", Path.home() / ".imi"))
DATA_DIR = Path(os.environ.get("IMI_DATA_DIR", IMI_HOME / "data"))
RAW_DIR = DATA_DIR / "raw"        # untouched downloads, one sub-dir per dataset
CLEAN_DIR = DATA_DIR / "clean"    # canonical parquet, one file per dataset
LEDGER_PATH = REPO / "ledger" / "experiments.jsonl"
HOLDOUT_LOG = REPO / "ledger" / "holdout_access.jsonl"
REGISTRY_PATH = REPO / "datasets" / "registry.yaml"

TZ = "Asia/Kolkata"

# --- Chronological split (fixed 2026-12-18, before any experiment was run) ---
# Development: everything strictly before HOLDOUT_START. All hypothesis generation,
#   feature engineering, model selection and walk-forward validation happen here.
# Holdout ("final test"): HOLDOUT_START onwards. Loaders strip it by default.
#   It is opened once per *promoted champion*, never for tuning; every access is logged.
DEV_START = pd.Timestamp("2008-01-01")
HOLDOUT_START = pd.Timestamp("2023-01-01")

TRADING_DAYS_PER_YEAR = 248  # NSE average
