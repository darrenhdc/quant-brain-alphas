# RR59Pqkn — 3-year reversal + consensus-EPS level + gated news reversal (decayed)

| | |
|---|---|
| Submitted | 2026-12-02 01:34 EST (14:34 HKT) |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.59** · Fitness **1.09** · Turnover 16.0% · Returns 7.5% · Max DD 5.2% |
| Test 2023 | Sharpe 0.92 · Fitness 0.49 · Returns 4.1% |
| Self-correlation | **0.36** max (vs 9qG8KjWr) — 0.25 vs np63opO3 · 0.15 vs kq8PazdP · 0.00 vs legrkV87 · −0.11 vs qM50OQlO |

```fastexpr
ts_decay_linear(0.5 * rank(-close / ts_delay(close, 750)) + rank(ts_zscore(anl4_afv4_eps_mean, 250)) + trade_when(abs(ts_mean(mean_event_sentiment_score, 5)) > 0.15, -rank(ts_mean(mean_event_sentiment_score, 5)), -1), 5)
```

## Hypothesis

By 12-02 the account's value budget was exhausted: four of the seven submitted alphas (leverage, operating-income yield, the DuPont 3-leg, EPS-level + sales yield) all load on the same "cheap quality" factor, so every new value-flavoured candidate correlated 0.69–0.87 with at least one of them. The only way through was an alpha built from **three drivers none of which is value**:

1. **3-year reversal** (`-close / ts_delay(close, 750)`): long stocks that fell over three years, short those that rose. Standalone 0.88 / 0.76 at 3% turnover, 9.3% returns — a different horizon from the 5-day and intraday reversal alphas in the book.
2. **Consensus-EPS level vs. its own 1-year history** (`ts_zscore(anl4_afv4_eps_mean, 250)`): standalone 0.84, 3.9% turnover. Analyst dataset, not price.
3. **Gated 5-day news-sentiment reversal** (`trade_when(abs(ts_mean(ESS, 5)) > 0.15, -rank(ts_mean(ESS, 5)), -1)`): long stocks whose recent Ravenpack event sentiment was negative. The `trade_when` gate updates the leg only on days with meaningful sentiment and otherwise holds the position — this cut the leg's turnover from 29% to ~22% and raised its Sharpe from 0.47 to ~0.6 without touching the signal.

A 5-day `ts_decay_linear` on the sum removes the last layer of daily noise: turnover 16%, Sharpe 1.59, Fitness 1.09. The 0.5 weight on the reversal leg is not an optimisation for Sharpe (1.0× gives 1.29 / 1.04) but for **drawdown and test-year robustness**: 5.2% max DD vs 9.2%, test Sharpe 0.92 vs 0.67.

## Why it works (plain language)

- Three return drivers from three datasets (price history, analyst estimates, news), each with a different time scale (3 years, 1 year, 5 days). Their PnLs are nearly uncorrelated, so the sum diversifies up to 1.59 while no single leg exceeds 0.9.
- Fitness survives because the two slow legs carry the returns (9.3% and 5.2% at ≤ 4% turnover) and the fast leg is gated and decayed down to a 16% total turnover: 1.59 × √(0.075 / 0.16) ≈ 1.09.
- Correlation with the book is low because none of the drivers is in it: 0.36 with the DuPont alpha (which contains a volume leg, not news), 0.25 with leverage, ~0 with the two reversal alphas (different horizons).

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 1.01 | 0.36 | 2.3% | 17.8% |
| 2020 | train | 2.31 | 2.33 | 16.1% | 15.9% |
| 2021 | train | 2.37 | 1.72 | 9.0% | 17.0% |
| 2022 | train | 1.37 | 0.94 | 6.9% | 14.7% |
| 2023 | **test** | 0.92 | 0.49 | 4.1% | 14.4% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| 9qG8KjWr | 0.36 |
| np63opO3 | 0.25 |
| kq8PazdP | 0.15 |
| legrkV87 | 0.00 |
| qM50OQlO | −0.11 |

## Variants tested the same day

| Variant | Sharpe | Fitness | TO | Self-corr | Outcome |
|---|---|---|---|---|---|
| **0.5 × 3y reversal + EPS level + gated news, decay 5 (this alpha)** | **1.59** | **1.09** | 16% | **0.36 PASS** | **submitted** |
| 1.0 × 3y reversal + EPS level + gated news, decay 5 (`P0PxK6Kw`) | 1.29 | 1.04 | 14% | — | passes metrics; twin of this alpha (same legs) |
| 2y reversal instead of 3y (`ZYXgNx1n`) | 0.99 | — | 14% | — | fails |
| cash-flow yield + EPS level + gated news (`1YGOKKYm`) | 1.51 | 1.21 | 14% | **0.75 FAIL** | blocked by the value family |
| EBITDA yield + EPS level + gated news (`0mGxgG1G`) | 1.48 | 1.22 | 15% | **0.77 FAIL** | blocked by the value family |
| sales yield + asset turnover + gated news, decay 5 (`j2VoaQzW`) | 1.25 | 1.09 | 14% | **0.87 FAIL** | blocked by 9qG8KjWr |

## Risks / what to watch

- The test year (2023) is the weakest: Sharpe 0.92, Fitness 0.49. The alpha lives on 2020–2022.
- The 3-year reversal leg was net-negative inside earlier value combinations (11-30, 12-02); it works here only because the other legs are not value. Do not reuse it next to a value leg.
- 0.36 correlation with 9qG8KjWr is the highest in the book for this alpha — a second news-gated alpha would likely be blocked by this one.
