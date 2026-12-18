# Data contract

All ingestion lives in `imi/data/ingest_<name>.py`, exposing `build()` which downloads raw files to
`$IMI_DATA_DIR/raw/<name>/` (cached, never re-downloaded if present) and writes the clean parquet via
`imi.data.store.save(name, df)`. Data is **not** committed to git; code that rebuilds it is.

Clean-table rules are enforced by `store.save` (see its docstring): `date`, tz-aware `available_at`,
unique keys, no forward fill.

## Choosing `available_at` (be conservative — when unsure, later)
| Kind | Rule |
|---|---|
| NSE/BSE EOD prices, bhavcopy, delivery, F&O OI | date 18:30 IST (published after close) |
| FII/DII provisional flows | date 19:30 IST; final NSDL figures T+1 |
| India VIX close | date 15:30 IST |
| US/Europe closes | their local close converted to IST (US close for date D = D+1 ~02:30 IST) |
| Asia same-day (Nikkei, HSI) | not available before the 09:15 NSE open unless intraday data is used |
| Monthly macro (CPI, IIP, trade) | actual release date if known, else reference-month end + documented lag |
| Revised series (GDP, IIP, CPI) | only first-print values with release date; otherwise status `caution` and lag ≥ 1 full release cycle |
| Weather observations (reanalysis) | date + 1 day 06:00 IST minimum; ERA5 final has ~5 day lag → document |
| Search trends | Google Trends is re-normalised retroactively → `caution`; lag ≥ 3 days |

Every dataset gets a `datasets/registry/<name>.yaml` file with: source, url, coverage, frequency,
update_lag, missing, reliability, license, pit_rule, revisions, ingest, status.
`status: rejected` entries stay in the registry with the reason — negative results are information.

## Survivorship
Stock universes must be point-in-time (index membership as of each date). A universe built from
*today's* constituents is flagged `survivorship: biased` and results on it cannot be promoted.

## Holdout
`store.load()` strips rows on/after `config.HOLDOUT_START` (2023-01-01). Ingestion may download the
full history, but no agent may look at, plot, or compute statistics on holdout rows.
