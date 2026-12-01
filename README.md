# WorldQuant BRAIN — Alpha Research Log

A public research journal of my work on the [WorldQuant BRAIN](https://platform.worldquantbrain.com) platform: hypotheses, backtests, rejected candidates, correlation analysis, and what I learned about how the Challenge is actually scored.

**Public profile:** https://platform.worldquantbrain.com/profile/public/DT50466

> Everything here is in-sample backtest research (2019–2023, USA equities). Nothing is investment advice. Submitted alphas are governed by the BRAIN User Agreement; the formulas are shared for learning, and no platform data is redistributed.

## Status (as of 2026-12-02, 00:20 HKT)

| | |
|---|---|
| Level | Bronze → next: Silver (5,000) · Gold (10,000) |
| Submitted / ACTIVE alphas | **5** |
| Challenge score | 2,000 locked (2026-11-28) · 2026-11-30 (2 alphas) posts 16:00 HKT 12-01 · 2026-12-01: 0 submitted (17 candidates, none cleared both the metrics and the self-correlation gate) |
| Leaderboard | ~26,647 / 76,921 |
| Goal | 10,000 points → eligibility for the BRAIN Research Consultant program |

## Submitted alphas

| ID | Idea | Sharpe (IS) | Fitness | Turnover | Self-corr | Submitted (EST) |
|---|---|---|---|---|---|---|
| [legrkV87](alphas/legrkV87.md) | 5-day reversal, gated on above-average volume | 1.58 | 1.15 | 38% | 0.00 (first) | 2026-11-28 |
| [np63opO3](alphas/np63opO3.md) | Low-leverage premium (`-equity/assets`) | 1.55 | 1.28 | 1.8% | 0.00 | 2026-11-28 |
| [akRolgLR](alphas/akRolgLR.md) | Operating profitability vs. market cap, 1y time-series rank | 1.42 | 1.06 | 13% | 0.32 | 2026-11-28 |
| [kq8PazdP](alphas/kq8PazdP.md) | 3-day intraday (open→close) reversal | 1.80 | 1.07 | 52% | 0.57 | 2026-11-30 |
| [qM50OQlO](alphas/qM50OQlO.md) | Price–volume correlation + Amihud illiquidity (combined) | 1.43 | 1.02 | 14% | 0.25 | 2026-11-30 |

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

## Reading order

1. [`alphas/`](alphas/) — what was submitted and why.
2. [`research-log/`](research-log/) — day-by-day: every candidate tested, what failed, why.
3. [`notes/scoring-rules.md`](notes/scoring-rules.md) — how the Challenge actually scores (from the official docs).
4. [`notes/pitfalls.md`](notes/pitfalls.md) — platform quirks and engineering lessons.

## Tooling

- `scripts/pnl_correlation.py` — stdlib-only; correlation of two PnL series exported from the official API (`/alphas/{id}/recordsets/pnl`). No credentials are stored in this repo.

## License

MIT — see [LICENSE](LICENSE).
