# QPWO5rlr — consensus-EPS level vs. its own history + sales yield (weighted)

| | |
|---|---|
| Submitted | 2026-12-01 22:53 EST |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.55** · Fitness **1.35** · Turnover 3.9% · Returns 9.4% · Max DD 6.4% · Margin 48 bps |
| Test 2023 | Sharpe 0.95 · Fitness 0.56 · Returns 4.5% |
| Self-correlation | **0.58** max (vs np63opO3) — 0.54 vs akRolgLR · 0.49 vs 9qG8KjWr · 0.16 vs qM50OQlO · −0.09 vs legrkV87 |

```fastexpr
rank(ts_zscore(anl4_afv4_eps_mean, 250)) + 0.6 * rank(sales / cap)
```

## Hypothesis

Two legs from two datasets, each too weak alone:

1. **Consensus-EPS level vs. its own 1-year history** (`ts_zscore(anl4_afv4_eps_mean, 250)`) — is the current mean EPS estimate high or low relative to the stock's own past year? Unlike the 63-day *revision* (0.54 standalone, noisy), the level-in-history form was 0.84 / 0.54 at 3.9% turnover. Analyst dataset, so a different return driver from everything else in the book.
2. **Sales yield** (`sales / cap`) — the product of the two DuPont factors used in 9qG8KjWr. Standalone 1.09 / 1.07 at 2.2% turnover, 2023 test Sharpe 1.33.

The equal-weighted sum (`rK09zap8`) scored **1.60 / 1.51** — the best raw metrics of any alpha in the book — but failed self-correlation at 0.72 against both the leverage alpha and 9qG8KjWr, because the value leg dominates the PnL. Down-weighting the value leg to 0.6 brought self-correlation to 0.58 while keeping 1.55 / 1.35.

## Why it works (plain language)

- Diversification across datasets: an analyst-estimate signal and a fundamental valuation signal have low PnL correlation with each other and with the price–volume and reversal alphas.
- The weight on the value leg is a **correlation budget**, not an optimisation: 1.0 → 0.72 (fail), 0.6 → 0.58 (pass), 0.45 → 1.44 / 1.19, 0.3 → 1.28 / 0.99 (fails Fitness, which must be strictly > 1.0).
- Low turnover (3.9%) means the Fitness denominator sits at the 12.5% floor, so Fitness ≈ Sharpe × √(returns / 0.125): 1.55 × √(0.094 / 0.125) ≈ 1.35.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | −0.12 | −0.02 | −0.3% | 4.0% |
| 2020 | train | 0.60 | 0.27 | 2.6% | 4.2% |
| 2021 | train | 3.10 | 4.26 | 23.7% | 4.0% |
| 2022 | train | 1.81 | 2.06 | 16.2% | 3.9% |
| 2023 | **test** | 0.98 | 0.59 | 4.5% | 3.6% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| np63opO3 | 0.58 |
| akRolgLR | 0.54 |
| 9qG8KjWr | 0.49 |
| qM50OQlO | 0.16 |
| legrkV87 | −0.09 |

## Variants tested the same day

| Variant | Sharpe | Fitness | Self-corr | Outcome |
|---|---|---|---|---|
| `rank(ts_zscore(eps_mean, 250))` alone | 0.84 | 0.54 | — | Sharpe |
| `rank(sales / cap)` alone | 1.09 | 1.07 | — | Sharpe |
| equal weight (`rK09zap8`) | 1.60 | 1.51 | **0.72 FAIL** | blocked by np63opO3 and 9qG8KjWr |
| **0.6 × value (this alpha)** | **1.55** | **1.35** | **0.58 PASS** | **submitted** |
| 0.45 × value (`88GVKL8m`) | 1.44 | 1.19 | — | held: passes metrics, lower than 0.6 |
| 0.3 × value (`0mGxKde8`) | 1.28 | 0.99 | — | Fitness fails (strictly > 1.0) |
| `rank(sales / cap) + rank(-close / ts_delay(close, 750))` | 0.90 | — | — | 3-year reversal drags it down |

## Risks / what to watch

- 2019 is flat and 2023 (test) Sharpe is 0.95 — the alpha's strength is concentrated in 2021–2022, like the value factor itself.
- 0.54 correlation with the operating-income-yield alpha: both are "cheap profitability"; a third alpha in this family will be blocked.
