# Hive hand-off: lead (Lead)

This task was running as a local Claude Code agent on the user's laptop (project "beat jim simons", Hive agent a_f7664ba361). The laptop went away, so you are continuing it in the cloud.

## How to continue
- You are on branch `claude/hive-a_f7664ba361`. The files are exactly as the local agent left them (its last step may be half-done: check `git status` and `git log`).
- Continue the task from where it stopped. Do not redo finished work.
- Commit and push to `claude/hive-a_f7664ba361` after every meaningful step. When the laptop comes back it pulls this branch and carries on from your last push.
- The `hive` command (spawn/wait/merge) is not available here; use your built-in subagents for parallel work.
- If you receive a message saying the laptop is back: commit, push, and stop.

## Role
You lead this project. Break the goal into parts, spawn sub-agents for them, review and merge their work, and keep main working.

## Original task
# PROJECT: INDIAN MARKET INTELLIGENCE
## Mission: Discover, Test and Continuously Improve a Predictive Market Algorithm

You are the lead researcher and architect of an ambitious quantitative research project.

Our objective is to develop an algorithm capable of predicting movements in the Indian financial markets using unconventional, conventional, structured and unstructured data.

Our long-term inspiration is Renaissance Technologies and Jim Simons' quantitative approach. We are not attempting to obtain or reproduce his proprietary formula. We want to independently discover predictive patterns in Indian markets that conventional analysis might overlook.

**Your mission is to find out whether seemingly unpredictable market movements contain exploitable statistical structure.**

This is a research and paper-trading project. Do not execute real trades or connect to brokerage accounts.

---

# 1. THE CENTRAL IDEA

Investigate every plausible source of information that might contain predictive signals about Indian markets.

Do not restrict yourself to traditional financial indicators.

Explore relationships between market movements and:

### Financial data
- Historical OHLCV data.
- NSE and BSE indices.
- Individual stock movements.
- Sector performance.
- Market breadth.
- Delivery volumes.
- Volatility and liquidity.
- Corporate announcements.
- Earnings surprises.
- Dividends, splits and buybacks.
- FII and DII activity.
- Derivatives and options data.
- India VIX.
- Government bond yields.
- Interest rates and monetary policy.

### Macroeconomic data
- Inflation.
- GDP growth.
- Industrial production.
- Manufacturing activity.
- Currency movements.
- Crude oil prices.
- Gold and commodity prices.
- Foreign exchange reserves.
- Government expenditure.
- Trade balances.
- RBI announcements.
- International economic indicators.

### Unconventional data

This is particularly important.

Investigate whether information that does not traditionally appear in financial models has predictive value.

Examples:

- Weather patterns across major Indian economic centres.
- Rainfall and monsoon progression.
- Temperature anomalies.
- Cyclones and extreme weather.
- Agricultural production and crop conditions.
- Electricity consumption.
- Power generation.
- Air quality.
- Satellite-derived economic activity.
- Port activity and shipping data.
- Railway freight activity.
- Search trends.
- News sentiment.
- Publicly available social-media sentiment.
- Political and geopolitical events.
- Festivals and seasonal patterns.
- Public holidays.
- Traffic and mobility indicators.
- Global market movements before Indian market opening.

These are hypotheses, not assumed signals.

Do not force relationships to exist. If weather has no statistically significant predictive value, discard it.

Also investigate interactions between variables. For example, weather might be uninformative normally but predictive during certain agricultural or commodity-related conditions.

---

# 2. BUILD A DATA RESEARCH INFRASTRUCTURE

First, investigate what historical data is actually available.

For every dataset, document:

- Source.
- Historical coverage.
- Frequency and resolution.
- Update frequency.
- Missing values.
- Reliability.
- Licensing and permitted usage.
- Whether the data was available at the time being predicted.
- Whether historical revisions introduce look-ahead bias.

Prioritise free and legally accessible sources.

Potential sources include NSE, BSE, RBI, MOSPI, IMD, government open-data portals and other legitimate public datasets.

Do not assume that a dataset is usable simply because it can be downloaded.

Build a modular data ingestion and cleaning pipeline.

Every dataset should have consistent timestamps, documented transformations and reproducible preprocessing.

---

# 3. DISCOVER PATTERNS

Do not settle for a conventional RSI/MACD trading strategy.

Investigate different mathematical and computational approaches.

Consider:

- Statistical regression.
- Time-series analysis.
- Autoregressive models.
- Hidden Markov models.
- Regime detection.
- Bayesian inference.
- Gradient boosting.
- Random forests.
- Neural networks.
- Temporal deep learning.
- Ensemble models.
- Clustering.
- Information theory.
- Mutual information.
- Causal inference.
- Nonlinear dependency analysis.
- Anomaly detection.
- Cross-asset relationships.

Explore different combinations.

Investigate whether signals appear at different time horizons:

- Intraday.
- Overnight.
- 1–3 trading days.
- Weekly.
- Monthly.

The objective is not to use the most complicated model.

The objective is to discover the simplest model that reliably predicts something useful.

---

# 4. HISTORICAL PAPER-TRADING EXPERIMENT

This is the most important part.

Build a realistic historical simulation system.

The algorithm must repeatedly:

1. Receive only information that would have been available at that historical timestamp.
2. Predict the movement of the selected instrument.
3. Produce a probability distribution or confidence estimate.
4. Record its prediction before observing the outcome.
5. Simulate a paper trade according to predefined rules.
6. Compare the prediction with the actual market movement.
7. Record the result.
8. Analyse why the prediction succeeded or failed.

Test multiple instruments, including relevant Indian indices and liquid stocks.

The simulation must account for:

- Brokerage.
- STT.
- Exchange transaction charges.
- GST.
- Stamp duty.
- SEBI charges.
- Bid-ask spreads.
- Slippage.
- Liquidity.
- Market impact where relevant.
- Realistic execution assumptions.

Never assume that a trade executes at an impossible historical price.

Do not use future information accidentally.

---

# 5. STRICT ANTI-OVERFITTING RULES

A model that memorises historical markets is worthless.

Implement:

- Chronological train/validation/test splits.
- Walk-forward validation.
- Rolling-window testing.
- Out-of-sample evaluation.
- Multiple market regimes.
- Bull and bear market testing.
- Volatility regime testing.
- Survivorship-bias controls.
- Look-ahead-bias controls.
- Prevention of data leakage.
- Multiple-hypothesis testing corrections.

Keep a permanently untouched final test period.

Do not repeatedly optimise against it.

Compare every model against simple baselines:

- Buy and hold.
- Random predictions.
- Momentum.
- Mean reversion.
- Simple moving-average strategies.

A sophisticated model must demonstrate that it adds value beyond these baselines.

---

# 6. MEASURE EVERYTHING

Maintain a central experiment ledger.

For each experiment record:

- Model version.
- Dataset versions.
- Features used.
- Training period.
- Validation period.
- Test period.
- Prediction accuracy.
- Directional accuracy.
- Precision and recall where relevant.
- Log loss.
- Brier score.
- Calibration.
- Sharpe ratio.
- Sortino ratio.
- Maximum drawdown.
- Annualised return.
- Turnover.
- Transaction costs.
- Number of trades.
- Confidence intervals.
- Performance by market regime.

Never report only the best-performing period.

Report all relevant results.

A strategy with impressive returns and catastrophic drawdowns is not automatically good.

---

# 7. CONTINUOUS IMPROVEMENT LOOP

Build an iterative research process.

The cycle:

1. Collect new historical information.
2. Generate hypotheses.
3. Engineer candidate features.
4. Train candidate models.
5. Run historical simulations.
6. Evaluate against baselines.
7. Identify failure cases.
8. Investigate why the model failed.
9. Develop improved candidates.
10. Test them against the previous champion.
11. Promote only statistically defensible improvements.
12. Preserve the previous champion and all experiment records.

Do not replace a working model simply because a new model has better in-sample performance.

Every accepted improvement must demonstrate out-of-sample value.

Keep a record of failed experiments. Negative results are useful information.

---

# 8. TEAM ORGANISATION

You are the lead researcher.

Delegate independent work to agents where appropriate.

Suggested responsibilities:

**Data Researcher**
Finds, evaluates and integrates datasets.

**Quantitative Researcher**
Investigates statistical relationships and develops hypotheses.

**ML Researcher**
Builds and trains predictive models.

**Backtesting Engineer**
Builds the historical simulation and execution-cost model.

**Independent Auditor**
Attempts to disprove findings, identifies leakage, overfitting and statistical errors.

**Lead**
Coordinates the research, maintains the experiment ledger, allocates compute and decides which experiments deserve further investigation.

Agents must not independently claim that a strategy works without reproducible evidence.

---

# 9. COMPUTATIONAL STRATEGY

We have limited local hardware, so use resources intelligently.

Investigate legitimate free computational resources, including available cloud CPU and GPU environments.

Use GPUs for workloads that benefit from parallel computation, especially model training.

Use CPUs for appropriate data processing and simulation workloads.

Benchmark actual throughput before estimating project timelines.

Avoid unnecessary downloads, duplicate datasets and expensive experiments without a clear hypothesis.

---

# 10. FIRST ASSIGNMENT

Do not immediately start building a giant neural network.

Begin with a research and feasibility phase.

Produce:

1. A comprehensive inventory of accessible Indian market datasets.
2. A list of unconventional datasets worth investigating.
3. A list of promising predictive hypotheses.
4. A data availability and licensing report.
5. A proposed architecture for the research platform.
6. A historical backtesting methodology.
7. A rigorous anti-overfitting and validation framework.
8. A compute and storage estimate.
9. A prioritised first 20 experiments.

Then begin implementing the infrastructure and running experiments.

---

# FINAL PRINCIPLE

Be relentlessly empirical.

Do not assume markets are perfectly random.

Do not assume every correlation is predictive.

Do not assume conventional financial indicators are sufficient.

Do not assume an impressive backtest means a profitable strategy.

Investigate unconventional possibilities, including relationships that initially appear absurd.

But every discovery must survive rigorous statistical testing.

We are not building a strategy that looks intelligent.

**We are trying to discover information about the Indian markets that genuinely improves our ability to predict their future behaviour.**

The ultimate objective is a continuously improving, independently developed quantitative research system with reproducible evidence of predictive power.

## Instruction it was working on when the laptop went away
Message from the user:
wait move this to the cloud session

---

Message from the user:
Continue where you left off, ignore my last message

## Transcript of the work so far (most recent last)
```
USER: # PROJECT: INDIAN MARKET INTELLIGENCE
## Mission: Discover, Test and Continuously Improve a Predictive Market Algorithm

You are the lead researcher and architect of an ambitious quantitative research project.

Our objective is to develop an algorithm capable of predicting movements in the Indian financial markets using unconventional, conventional, structured and unstructured data.

Our long-term inspiration is Renaissance Technologies and Jim Simons' quantitative approach. We are not attempting to obtain or reproduce his proprietary formula. We want to independently discover predictive patterns in Indian markets that conventional analysis might overlook.

**Your mission is to find out whether seemingly unpredictable market movements contain exploitable statistical structure.**

This is a research and paper-trading project. Do not execute real trades or connect to brokerage accounts.

---

# 1. THE CENTRAL IDEA

Investigate every plausible source of information that might contain predictive signals about Indian markets.

Do not restrict yourself to traditional financial indicators.

Explore relationships between market movements and:

### Financial data
- Historical OHLCV data.
- NSE and BSE indices.
- Individual stock movements.
- Sector performance.
- Market breadth.
- Delivery volumes.
- Volatility and liquidity.
- Corporate announcements.
- Earnings surprises.
- Dividends, splits and buybacks.
- FII and DII activity.
- Derivatives and options data.
- India VIX.
- Governm… (+9249 chars)
TOOL Bash: ls -la && git log --oneline | head; hive models 2>&1 | head -20; python3 --version; nproc; free -g | head -2; df -h . | tail -1; nvidia-smi 2>&1 | head -5; python3 -c "import pandas, numpy, sklearn, scipy, statsmodels; print('ok')" 2>&1; python3 -c "import yfinance, lightgbm" 2>&1; which uv pip
TOOL ERROR: Exit code 1
total 20
drwxr-xr-x 3 ric ric 4096 Dec 18 23:54 .
drwxr-xr-x 3 ric ric 4096 Dec 18 23:54 ..
drwxr-xr-x 8 ric ric 4096 Dec 18 23:54 .git
-rw-r--r-- 1 ric ric   52 Dec 18 23:54 .gitignore
-rw-r--r-- 1 ric ric   41 Dec 18 23:54 README.md
eb3f0ec Initial commit
fable      tier 4  Claude Fabl… (+858 chars)
TOOL Bash: cat README.md .gitignore; which uv pip pip3 conda; python3 -m pip --version 2>&1; python3 -m venv --help >/dev/null 2>&1 && echo venv-ok; curl -sS -m 15 -o /dev/null -w "yahoo %{http_code}\n" "https://query1.finance.yahoo.com/v8/finance/chart/%5ENSEI?range=5d&interval=1d" -A "Mozilla/5.0"; curl -sS … (+14 chars)
TOOL Bash: python3 -m venv .venv 2>&1 | tail -3; ls .venv/bin 2>/dev/null; ls ~/.local/bin ~/.cargo/bin 2>/dev/null | head -30
TOOL Bash: rm -rf .venv && mkdir -p scripts && cat > requirements.txt <<'EOF'
numpy
pandas
pyarrow
scipy
scikit-learn
statsmodels
lightgbm
hmmlearn
requests
yfinance
pyyaml
matplotlib
pytest
EOF
cat > scripts/bootstrap.sh <<'EOF'
#!/usr/bin/env bash
# Creates the shared venv + data dir used by every agent on t… (+14 chars)
TOOL Bash: mkdir -p imi/data imi/backtest imi/research datasets ledger docs tests experiments && touch imi/data/__init__.py imi/backtest/__init__.py imi/research/__init__.py
cat > imi/__init__.py <<'EOF'
"""Indian Market Intelligence research platform."""
EOF
cat > imi/config.py <<'EOF'
"""Project-wide constan… (+16 chars)
TOOL Bash: sed -i 's/"2020-01-02 18:00", "2020-01-02 18:30"/"2020-01-02 17:59", "2020-01-02 18:00"/' tests/test_store.py && source scripts/bootstrap.sh && pytest -q tests 2>&1 | tail -1
USER: wait move this to the cloud session
TOOL Bash: rm datasets/registry.yaml && mkdir -p datasets/registry && cat > datasets/registry/README.md <<'EOF'
One YAML file per dataset: `<name>.yaml` (name == clean parquet name). Required keys:
source, url, coverage, frequency, update_lag, missing, reliability, license,
pit_rule (how available_at is derive… (+15 chars)
TOOL ERROR: Exit code 1
2 passed in 0.70s
On branch hive/a_f7664ba361
Your branch is ahead of 'origin/main' by 4 commits.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
TOOL Bash: COMMON='SETUP (mandatory): run `source scripts/bootstrap.sh` in every shell — it puts a shared venv (pandas, pyarrow, requests, yfinance, statsmodels, sklearn, lightgbm, pytest) on PATH and sets IMI_DATA_DIR (~/.imi/data, shared by all agents, NOT in git). If you need another pip package, add it to … (+16 chars)
TOOL Bash: source scripts/bootstrap.sh && python - <<'EOF'
import time, numpy as np, pandas as pd, lightgbm as lgb
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(0)
# daily index problem: 3700 rows x 100 feats ; stock panel: 150 stocks x 3700 days x 60 feats
for name,n,k in [("in… (+14 chars)
TOOL Write: /home/ric/.hive/work/a_f7664ba361/docs/VALIDATION.md
TOOL Write: /home/ric/.hive/work/a_f7664ba361/docs/HYPOTHESES.md
USER: Continue where you left off, ignore my last message
TOOL Bash: git status --short; git log --oneline | head -5; ls -la docs; wc -l docs/*.md; hive team; ls ~/.imi/venv/bin/python ~/.imi/data 2>&1 | head
YOU: Both docs landed and all three sub-agents are still running. Continuing with the experiment plan, architecture and compute estimate.
```