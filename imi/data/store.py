"""Canonical dataset store.

Contract for every clean dataset (parquet at CLEAN_DIR/<name>.parquet):
  * `date`          - datetime64[ns], tz-naive, the IST calendar date the observation refers to.
  * `available_at`  - datetime64[ns, Asia/Kolkata], the earliest moment the row was PUBLICLY
                      knowable (publication time, not reference time). Be conservative.
                      A feature may only be used for a decision taken at time T if available_at <= T.
  * optional `symbol` for panel data; then (date, symbol) is unique, else date is unique.
  * remaining columns are values. No forward-filling at ingestion time.
Every dataset must have an entry in datasets/registry/<name>.yaml (see docs/DATA_CONTRACT.md).

The holdout period (>= config.HOLDOUT_START) is stripped by `load` unless holdout=True,
and each holdout read is appended to ledger/holdout_access.jsonl.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone

import pandas as pd
import yaml

from imi import config


def path(name: str):
    return config.CLEAN_DIR / f"{name}.parquet"


def save(name: str, df: pd.DataFrame) -> None:
    """Validate against the contract and write."""
    if name not in registry():
        raise ValueError(f"{name!r} has no entry in datasets/registry/<name>.yaml - document it first")
    for col in ("date", "available_at"):
        if col not in df.columns:
            raise ValueError(f"{name}: missing required column {col!r}")
    if df["date"].dt.tz is not None:
        raise ValueError(f"{name}: `date` must be tz-naive (IST calendar date)")
    if str(df["available_at"].dt.tz) != config.TZ:
        raise ValueError(f"{name}: `available_at` must be tz-aware {config.TZ}")
    if df["available_at"].isna().any():
        raise ValueError(f"{name}: null available_at")
    if (df["available_at"].dt.tz_localize(None) < df["date"]).any():
        raise ValueError(f"{name}: available_at earlier than the date it describes")
    key = ["date", "symbol"] if "symbol" in df.columns else ["date"]
    if df.duplicated(key).any():
        raise ValueError(f"{name}: duplicate {key}")
    config.CLEAN_DIR.mkdir(parents=True, exist_ok=True)
    df.sort_values(key).reset_index(drop=True).to_parquet(path(name), index=False)


def load(name: str, *, holdout: bool = False, reason: str = "") -> pd.DataFrame:
    df = pd.read_parquet(path(name))
    if holdout:
        _log_holdout(name, reason)
        return df
    # Strip on BOTH clocks: a row describing 2022 but published in 2023 is holdout information.
    cutoff = config.HOLDOUT_START
    keep = (df["date"] < cutoff) & (df["available_at"].dt.tz_localize(None) < cutoff)
    return df[keep].reset_index(drop=True)


def _log_holdout(name: str, reason: str) -> None:
    if os.environ.get("IMI_UNLOCK_HOLDOUT") != "1" or not reason:
        raise PermissionError(
            "Holdout is locked. Opening it requires IMI_UNLOCK_HOLDOUT=1, a reason, "
            "and lead sign-off (see docs/VALIDATION.md)."
        )
    config.HOLDOUT_LOG.parent.mkdir(parents=True, exist_ok=True)
    with open(config.HOLDOUT_LOG, "a") as f:
        f.write(json.dumps({"ts": datetime.now(timezone.utc).isoformat(),
                            "dataset": name, "reason": reason}) + "\n")


def registry() -> dict:
    """name -> metadata, from datasets/registry/<name>.yaml"""
    return {p.stem: (yaml.safe_load(p.read_text()) or {})
            for p in sorted(config.REGISTRY_DIR.glob("*.yaml"))}


def asof_join(decisions: pd.DataFrame, feature: pd.DataFrame, *, decision_time: str = "decision_time",
              by: str | None = None, max_age: pd.Timedelta | None = None) -> pd.DataFrame:
    """Point-in-time join: for each decision row attach the latest feature row with
    available_at <= decision_time. This is the ONLY sanctioned way to attach features.
    `max_age` drops matches staler than the given age (prevents silently using dead series)."""
    left = decisions.sort_values(decision_time)
    right = feature.sort_values("available_at").rename(columns={"date": "feature_date"})
    out = pd.merge_asof(left, right, left_on=decision_time, right_on="available_at",
                        by=by, direction="backward", tolerance=max_age,
                        allow_exact_matches=True)
    return out.sort_index()
