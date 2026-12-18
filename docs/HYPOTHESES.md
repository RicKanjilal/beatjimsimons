# Predictive hypotheses

Each has a mechanism (why it might exist), a reason it might persist (who is on the other side), and
the reason it might be an illusion. Prior = lead's subjective probability, before any test, that it shows
statistically defensible out-of-sample predictive power. Tradability after costs is a separate, lower bar.

## A. Cross-market / overnight information flow
| # | Hypothesis | Mechanism | Risk of illusion | Prior |
|---|---|---|---|---|
| H1 | US close-to-close (S&P, Nasdaq, VIX change, DXY, US10Y) predicts Nifty **overnight gap** (prev close → open) | Mechanical information transmission | Certainly real, but the gap is not tradable at the previous NSE close without knowing the US close (US closes ~02:00 IST). Only GIFT Nifty trades then. | 95% predictive / ~0% tradable in cash |
| H2 | After controlling for the gap, US/Asia overnight moves predict Nifty **open-to-close** (over/under-reaction of the opening gap) | Gap over-reaction by retail at open; or slow diffusion | Tiny effect, sign unstable across regimes | 25% |
| H3 | India ADRs / INDA ETF US-session return, residual to S&P, predicts next-day stock/sector open-to-close | India-specific news priced in US hours | Mostly in the open | 20% |
| H4 | USDINR, Brent, gold changes predict sector relative returns next day (IT vs. Energy vs. Auto) | Slow sector re-pricing of macro shocks | Fast markets; likely same-day only | 20% |

## B. Flows and positioning
| # | Hypothesis | Mechanism | Risk | Prior |
|---|---|---|---|---|
| H5 | FII net cash flow (published ~19:30) predicts next 1-5 day index returns | Flow persistence; FIIs trade programmes over days | Flows chase returns (contemporaneous), predictive part small | 30% |
| H6 | DII flow absorbs FII selling: FII-sell + DII-buy days followed by reversal | Liquidity provision premium | — | 20% |
| H7 | FII index-futures net long/short ratio (participant OI) extremes predict 1-4 week reversals | Crowded positioning | Few independent extreme episodes → low power | 25% |
| H8 | Delivery-percentage spikes with price up predict stock continuation over 5-20 d | Informed accumulation takes delivery | Data-mined folklore; survivorship | 20% |
| H9 | Index put/call OI ratio and India VIX term/level changes predict next-day/week returns | Hedging demand = risk-premium signal | Well known | 20% |

## C. Volatility and regimes
| # | Hypothesis | Mechanism | Risk | Prior |
|---|---|---|---|---|
| H10 | **Volatility** (not direction) is strongly predictable (HAR/GARCH on realised range + VIX) and can time exposure (vol-targeting improves Sharpe) | Vol clustering | Vol-timing gains are regime-dependent (Moreira-Muir debate) | 90% vol predictable / 40% improves risk-adjusted return |
| H11 | A 2-3 state HMM on returns/vol/breadth identifies regimes in real time in which momentum vs. mean-reversion pays | Regime-dependent autocorrelation | Regimes obvious only in hindsight; filtered probabilities lag | 20% |
| H12 | Variance risk premium (VIX² − realised var) predicts 1-month index returns | Compensation for risk | Short India VIX history (2008→), overlapping returns | 30% |

## D. Cross-section of stocks
| # | Hypothesis | Mechanism | Risk | Prior |
|---|---|---|---|---|
| H13 | Short-term reversal (1-5 d) in liquid stocks, residual to sector | Liquidity provision | Eaten by costs (STT 0.1% each side on delivery!) | 60% gross / 15% net |
| H14 | 12-1 month momentum and 52-week-high proximity | Under-reaction | Known; crashes; survivorship | 55% gross / 30% net monthly |
| H15 | Sector lead-lag: large-cap/sector index returns lead mid/small-caps by 1-2 d | Slow diffusion, non-synchronous trading | Stale-price artefact, not tradable | 35% |
| H16 | Post-earnings-announcement drift | Under-reaction | Need point-in-time announcement timestamps & consensus | 40% (data-limited) |

## E. Calendar and structure
| # | Hypothesis | Mechanism | Risk | Prior |
|---|---|---|---|---|
| H17 | Overnight vs. intraday return decomposition: persistent sign differences (index and stocks) | Who trades when (institutions at close, retail at open) | Large gross, STT-intraday costs | 50% gross |
| H18 | F&O expiry-week, turn-of-month, pre-holiday, Budget-day, Muhurat effects | Flows (SIP inflows early month), hedging unwinds | Classic data-mining; must pass FDR | 20% each, turn-of-month 35% |
| H19 | Day-of-week | — | Almost surely noise today | 5% |

## F. Unconventional
| # | Hypothesis | Mechanism | Risk | Prior |
|---|---|---|---|---|
| H20 | Monsoon cumulative rainfall departure (June-Sept) predicts relative returns of FMCG / Auto (tractors, 2-wheelers) / fertiliser vs. Nifty over following weeks | Rural income → demand; slow incorporation | ~15 monsoon seasons = tiny sample; IMD forecasts already priced | 15% |
| H21 | Mumbai weather (cloud cover, extreme rain, heat) affects same/next-day returns or volume (mood / attendance literature: Saunders 1993, Hirshleifer-Shumway 2003) | Trader mood; 26-Jul-2005-style disruption | Electronic, national market; effect in literature is tiny and fragile | 5% |
| H22 | Temperature anomaly → power demand → power/utility & gas stocks | Fundamental demand | Monthly effect, priced via published demand data | 10% |
| H23 | Electricity demand / rail freight / GST / port cargo surprises nowcast IIP/earnings and predict cyclicals | Real-activity nowcast before official data | Release lags; short clean history | 15% |
| H24 | News tone/volume (GDELT India) or search-trend spikes predict next-day volatility (not direction) | Attention → volume/vol | Vol already predicted by its own lags; marginal gain? | 25% for vol, 5% for direction |
| H25 | Air quality (Delhi/Mumbai AQI) → returns | Mood/health literature | Very likely spurious; seasonal confound (winter) | 3% |
| H26 | Cyclone landfalls / extreme events → insurers, cement, regional names | Damage / rebuilding | Handful of events | 5% |
| H27 | Interaction: weather is informative only during Kharif sowing (Jun-Jul) for agri-linked sectors, and crude only matters when USDINR is weakening | Conditional relevance | Interactions multiply the hypothesis count → heavy FDR penalty | 10% |

## G. Model-driven (no specific story)
| # | Hypothesis | Prior |
|---|---|---|
| H28 | A regularised linear / GBM ensemble over all point-in-time features beats the best single-family signal out-of-sample on next-day index direction | 25% |
| H29 | Nonlinear dependence (mutual information, distance correlation) reveals predictable structure invisible to linear IC | 10% |
| H30 | Cross-sectional GBM ranking of stocks (features: reversal, momentum, delivery, vol, sector, flows) yields a long-short IC > 0.02 OOS | 40% gross |

## Where edge is most plausible for *us*
Not speed (H1 is real but belongs to GIFT-Nifty arbitrageurs). Plausible niches: (i) risk/volatility
forecasting and exposure timing (H10, H12); (ii) slower flow/positioning signals at 1-20 day horizons
(H5, H7); (iii) cross-sectional stock signals at weekly/monthly turnover where delivery-trade costs
(~0.25% round trip) are survivable (H14, H30); (iv) conditional/unconventional effects only if they survive
FDR — we expect most of section F to be rejected and will say so.
