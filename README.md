# WorldQuant BRAIN — Alpha Research Log

A public research journal of my work on the [WorldQuant BRAIN](https://platform.worldquantbrain.com) platform: hypotheses, backtests, rejected candidates, correlation analysis, and what I learned about how the Challenge is actually scored.

**Public profile:** https://platform.worldquantbrain.com/profile/public/DT50466

> Everything here is in-sample backtest research (2019–2023, USA equities). Nothing is investment advice. Submitted alphas are governed by the BRAIN User Agreement; the formulas are shared for learning, and no platform data is redistributed.

## Status (as of 2026-12-06)

| | |
|---|---|
| Level | 🥇 **GOLD** — achieved 2026-12-04 |
| Submitted / ACTIVE alphas | **11** |
| Challenge score | **11,678** (10,000 threshold crossed 2026-12-04) |
| Leaderboard | **18,516** / 76,921 |
| Member since | 2026-10-02 |
| Next | BRAIN Research Consultant interview |
| Research cadence | Daily mining/archiving **paused** as of 2026-12-07 (Gold met); logs and alpha pages are complete through 12-04 |

> The alpha that crossed the 10,000 line was
> [`xAlZ7o3q`](alphas/xAlZ7o3q.md) — call–put implied-vol spread gated on put-call open
> interest, submitted 2026-12-04. At 16:32 HKT that day the score was 9,857 and Gold needed one
> qualifying alpha (143 points); this was it.

## Submitted alphas

| ID | Idea | Sharpe (IS) | Fitness | Turnover | Self-corr | Submitted (EST) |
|---|---|---|---|---|---|---|
| [xAlZ7o3q](alphas/xAlZ7o3q.md) | Call–put implied-vol spread, gated on put-call open interest (`trade_when(pcr_oi_270 < 1, ...)`) | ≈1.87 | ≈1.07 | ~60% | — | 2026-12-04 |
| [legrkV87](alphas/legrkV87.md) | 5-day reversal, gated on above-average volume | 1.58 | 1.15 | 38% | 0.00 (first) | 2026-11-28 |
| [np63opO3](alphas/np63opO3.md) | Low-leverage premium (`-equity/assets`) | 1.55 | 1.28 | 1.8% | 0.00 | 2026-11-28 |
| [akRolgLR](alphas/akRolgLR.md) | Operating profitability vs. market cap, 1y time-series rank | 1.42 | 1.06 | 13% | 0.32 | 2026-11-28 |
| [kq8PazdP](alphas/kq8PazdP.md) | 3-day intraday (open→close) reversal | 1.80 | 1.07 | 52% | 0.57 | 2026-11-30 |
| [qM50OQlO](alphas/qM50OQlO.md) | Price–volume correlation + Amihud illiquidity (combined) | 1.43 | 1.02 | 14% | 0.25 | 2026-11-30 |
| [9qG8KjWr](alphas/9qG8KjWr.md) | DuPont: book-to-market + asset turnover + 5d/60d volume ratio (three legs) | 1.34 | 1.05 | 19% | 0.67 | 2026-12-01 |
| [QPWO5rlr](alphas/QPWO5rlr.md) | Consensus-EPS level vs. own 1y history + 0.6 × sales yield | 1.55 | 1.35 | 4% | 0.58 | 2026-12-01 |
| [RR59Pqkn](alphas/RR59Pqkn.md) | 3-year reversal + consensus-EPS level + gated 5d news reversal (decayed) | 1.59 | 1.09 | 16% | 0.36 | 2026-12-02 |
| [P0PAP6qq](alphas/P0PAP6qq.md) | Option volatility risk premium (IV/Parkinson) + call–put implied-vol spread, backfilled | 1.80 | 1.07 | 23% | 0.53 | 2026-12-03 |
| [1YGR3w9Q](alphas/1YGR3w9Q.md) | Overnight/daytime tug-of-war frequency (Akbas 2022) + contrarian composite score, decayed | 1.35 | 1.03 | 11% | 0.68 | 2026-12-03 |

Each page has the formula, hypothesis, IS/test metrics, yearly breakdown, correlation with my other alphas, and a plain-language "why it works".

## Method

```
hypothesis → simulate → pre-checks → self-correlation → submit → log
```

- **Simulation settings:** USA · Delay 1 · TOP3000 · Neutralization Subindustry · Decay 4 · Truncation 0.08 · IS 2019-01→2023-12, test period P1Y (2023 held out).
- **Pre-checks (platform):** Sharpe ≥ 1.25 · Fitness ≥ 1.0 · 1% ≤ Turnover ≤ 70% · sub-universe Sharpe · concentrated weight.
- **Self-correlation (my own gate):** Pearson correlation of daily PnL changes against every alpha I have already submitted; must be < 0.7. Computed with [`scripts/pnl_correlation.py`](scripts/pnl_correlation.py) from the platform's PnL recordsets — results match the platform's own `selfCorrelation` figure to ~0.02.
- **Daily log:** one file per BRAIN day (EST) in [`research-log/`](research-log/), including every rejected candidate and the reason.

## Key findings so far

1. **Short-term price reversal dominates this window — and saturates fast.** On TOP3000 + Subindustry over 2019–2023, only reversal-family signals cleared Sharpe 1.5; fundamentals, analyst revisions, options and news sentiment all came in under 1.1. But reversal variants correlate 0.74–0.97 with each other, so after one is submitted the rest fail self-correlation.
2. **Changing universe does not decouple a signal from itself.** The same reversal formulas on TOP1000 still correlate 0.74–0.91 with their TOP3000 twins.
3. **Weak, uncorrelated signals combine into submittable alphas.** Two non-reversal signals with Sharpe ≈ 1.0 each (price–volume correlation, Amihud illiquidity) rank-summed to 1.43 with < 0.25 correlation to the existing book — the first alpha that passed both the metrics and the correlation gate.
4. **Score is per day, not per alpha, and quality is the day's average.** Daily cap 2,000; 1–2 alphas typically reach it; padding with a weak alpha lowers the day's quality factor. See [`notes/scoring-rules.md`](notes/scoring-rules.md).
5. **When price–volume is exhausted, decompose a fundamental ratio.** The DuPont factors of sales yield — book-to-market (0.86) and asset turnover (0.91) — are weak alone, nearly uncorrelated with each other, and sum to 1.17; a volume leg lifts that to 1.34. The next day the same sales-yield leg, paired with a consensus-EPS signal, gave the book's best raw metrics (1.60 / 1.51).
7. **The value budget has a hard wall.** Once four value-family alphas are in the book (leverage, income yield, DuPont, EPS + sales yield), every value-flavoured candidate correlates 0.69–0.87 with one of them — two 1.5 / 1.2 candidates died on this in one day. The way out is alphas with **no value leg at all**: three drivers from three datasets (3-year reversal, EPS level vs. history, gated news reversal) cleared at 1.59 / 1.09 with max correlation 0.36.
9. **A dataset is not exhausted until its constructs are.** The option dataset had only produced negative IV-level results; two literature constructs from it — the volatility risk premium (IV ÷ Parkinson realized vol, 1.41 alone) and the call–put IV spread (1.61 alone) — became the strongest legs of the project and a 1.80 / 1.07 alpha with 0.5 correlation to the book. Sparse option fields must be `ts_backfill`ed or the CONCENTRATED_WEIGHT check fails on thin days (neutralization/universe changes do not fix it).
10. **Behavioural frequency is its own driver.** A *count* of overnight-gap-then-intraday-fade days (Akbas et al. 2022) carries 1.18 Sharpe at 13% turnover and correlates < 0.4 with the price-reversal alphas; paired with a slow contrarian score it cleared at 1.35 / 1.03. Magnitude-based reversal and frequency-based fading are different return sources.
8. **`trade_when` hold-gate + `ts_decay_linear` is the fitness lever for event-driven legs.** Gating a news-sentiment reversal on |sentiment| and holding otherwise cut turnover 29% → 22% and raised Sharpe 0.47 → 0.6; a 5-day decay took the full alpha to 16%.
6. **Self-correlation is a budget you spend with weights.** Equal-weight value + EPS level correlated 0.72 with the leverage alpha (fail); 0.6 × value brought it to 0.58 at nearly the same Sharpe (1.55 / 1.35). Value, low leverage and profitability-yield behave as one crowded "cheap quality" factor, so a fourth alpha from that family will be blocked.

## Reading order

1. [`alphas/`](alphas/) — what was submitted and why.
2. [`research-log/`](research-log/) — day-by-day: every candidate tested, what failed, why.
3. [`notes/scoring-rules.md`](notes/scoring-rules.md) — how the Challenge actually scores (from the official docs).
4. [`notes/pitfalls.md`](notes/pitfalls.md) — platform quirks and engineering lessons.

## Tooling

- `scripts/pnl_correlation.py` — stdlib-only; correlation of two PnL series exported from the official API (`/alphas/{id}/recordsets/pnl`). No credentials are stored in this repo.

## License

MIT — see [LICENSE](LICENSE).
