# Validation and anti-overfitting framework

Fixed on 2026-12-18, before any experiment was run. Changes to this file are methodology changes and
must be recorded in the ledger with a reason.

## 1. The three periods

| Period | Dates | Use |
|---|---|---|
| Development | 2008-01-01 → 2022-12-31 | Everything: exploration, features, model selection — but only through walk-forward (below). Contains GFC 2008, 2010-13 sideways/taper tantrum, 2014-17 bull, 2018 IL&FS/NBFC stress, COVID crash and rebound 2020-21, 2022 rate-hike drawdown. |
| Holdout (final test) | 2023-01-01 → latest | Locked. `store.load()` strips it. Opened **once per promoted champion**, with `IMI_UNLOCK_HOLDOUT=1`, a written reason, and a row in `ledger/holdout_access.jsonl`. |
| Live paper | from the day a champion is frozen | Forward predictions written to disk before the market opens. The only fully honest test. |

Rules for the holdout:
- No statistic, chart, or eyeballing of holdout rows — including "just checking the data loaded".
- A champion is frozen (code hash + parameters) *before* the holdout is opened. The holdout result is
  reported whatever it is. A model that fails the holdout is retired, not re-tuned and re-tested.
- Every holdout opening spends the holdout a little. We count openings; the holdout p-value threshold is
  Bonferroni-divided by the number of openings so far (α = 0.05 / k).

## 2. Inside development: purged walk-forward

- Expanding window, first train block ≥ 4 years (2008-2011), then test blocks of 1 year, refit yearly
  (monthly for fast models). Rolling 5-year windows are run as a robustness variant.
- Labels with horizon *h* days overlap: purge *h* days of training labels before each test block and
  embargo *h* days after.
- Hyper-parameters are chosen by nested walk-forward *inside the training block only*.
- The reported number for an experiment is the concatenation of all out-of-sample test blocks
  (2012 → 2022), never a single favourable block.
- Preprocessing (scalers, climatologies, PCA, feature selection, regime models) is fitted on the
  training block only. Full-sample z-scores are a leak.

## 3. Leakage controls

1. Every feature row carries `available_at`; features reach a decision only through
   `store.asof_join` (`available_at <= decision_time`).
2. Decision clocks are explicit: e.g. *pre-open* 09:00 IST (may use US close, Asia early session is
   **not** included unless we have intraday data), *pre-close* 15:15 IST (may not use today's close),
   *post-close* 18:30 IST (trades next open).
3. Fills happen strictly after the decision at a price not used in the signal.
4. Adjusted prices: back-adjustment factors use future corporate actions. Returns from adjusted prices are
   fine; *levels* of adjusted prices are never features.
5. Revised macro series are used only with first-print values or a lag ≥ one full release cycle.
6. Stock universes are point-in-time. Results on a present-day constituent list are labelled
   `survivorship: biased` and cannot be promoted.
7. Automatic leak tripwire: any single feature with out-of-sample daily IC > 0.15, or any strategy with
   net Sharpe > 3, is presumed to be a bug until an auditor signs it off.
8. Shuffle test: the pipeline is re-run with the label series permuted in blocks; it must produce ~zero edge.

## 4. Multiple-hypothesis control

- Every configuration that is run is logged — including the ones abandoned. `n_variants_tried` is
  mandatory in the ledger.
- Feature screens: Benjamini–Hochberg FDR at 10% across all features × horizons × instruments tested in
  that screen, with Newey–West or block-bootstrap p-values.
- Strategy Sharpe ratios: reported with the Deflated Sharpe Ratio using the *cumulative* number of trials
  in the ledger for that instrument/horizon family, and a White reality-check / SPA bootstrap p-value
  against the best baseline.
- Hypotheses are pre-registered in `docs/EXPERIMENTS.md` (hypothesis, features, test, pass criterion)
  before the code is run.

## 5. Baselines every model must beat (same simulator, same costs, same period)

Buy & hold · random direction (1000 seeds → distribution) · time-series momentum (20/60/250 d) ·
short-term mean reversion (1-5 d) · SMA crossover (50/200) · for classifiers: the unconditional base
rate (log-loss / Brier skill score must be > 0).

## 6. Promotion criteria (candidate → champion)

All of the following, on walk-forward out-of-sample data, net of full costs:
1. Brier / log-loss skill > 0 with block-bootstrap 95% CI excluding 0, **or** IC CI excluding 0.
2. Net Sharpe exceeds the best baseline; SPA p < 0.05; Deflated Sharpe probability > 0.95.
3. Positive net return in ≥ 60% of calendar years, and not negative in *both* bear regimes and
   high-vol regimes.
4. Max drawdown no worse than 1.25× buy-and-hold's over the same span (for long-biased strategies).
5. Survives cost stress (2× spread+slippage) and a one-day execution delay with Sharpe still > baseline.
6. Parameter stability: neighbouring hyper-parameters give the same sign of edge.
7. Independent auditor reproduces the number from a clean checkout and signs off on leakage.
8. Then, and only then: one holdout opening. Then live paper.

A challenger replaces the champion only if the paired block-bootstrap of (challenger − champion) daily
net returns has 95% CI above 0 out-of-sample. The old champion's code and records are kept.

## 7. What we report

All test blocks, all regimes, all instruments attempted, with confidence intervals. Failed experiments
are ledger rows with `verdict: rejected` and a note on why. Statements like "strategy X works" are not
permitted without a ledger row id and a reproducible command.

## 8. Honest priors

Daily index direction is close to a coin flip (base rate of up days ≈ 53-54%). A realistic, valuable
result is an out-of-sample IC of 0.02-0.05 or a net Sharpe improvement of 0.2-0.5 over baselines. Most
of the 20 first experiments are expected to be rejected. Anything much better is first treated as a bug.
