# 9qG8KjWr — DuPont value + asset turnover + volume ratio (three legs)

| | |
|---|---|
| Submitted | 2026-12-01 22:37 EST |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.34** · Fitness **1.05** · Turnover 18.7% · Returns 11.5% · Max DD 12.9% |
| Test 2023 | Sharpe 1.34 · Fitness 0.82 · Returns 7.1% |
| Self-correlation | **0.67** max (vs np63opO3) — 0.49 vs QPWO5rlr · 0.15 vs qM50OQlO · 0.12 vs akRolgLR · −0.05 vs legrkV87 |

```fastexpr
rank(assets / cap) + rank(sales / assets) + rank(ts_mean(volume, 5) / ts_mean(volume, 60))
```

## Hypothesis

After three days of exhausting price–volume space (50+ candidates), the way forward was the **fundamental ratio space**, where two of the five alphas already in the book live (leverage, operating-income yield). This alpha takes the DuPont decomposition of a stock's sales yield and uses its two factors as separate legs, then adds one microstructure leg to raise the Sharpe:

1. **Book-to-market** (`assets / cap`) — value. Standalone 0.86 / 0.77, turnover 2.4%, returns 10.1%.
2. **Asset turnover** (`sales / assets`) — efficiency. Standalone 0.91 / 0.70, turnover 1.9%, returns 7.4%. A different return driver from value (asset-light vs. asset-heavy businesses), low PnL correlation with the first leg.
3. **Volume ratio** (`ts_mean(volume, 5) / ts_mean(volume, 60)`) — recent volume surge relative to its 60-day average, long the surge. Standalone ≈ 0.90 at 24% turnover; too high-turnover to submit alone, but it lifted the two-leg fundamental combination from 1.17 to 1.34.

## Why it works (plain language)

- Each leg is rank-normalised, so the sum is an equal-weighted vote of three different return drivers.
- The two fundamental legs are slow (turnover ≈ 2%) and give the alpha its return; the volume leg is fast and gives it diversification, at the cost of pushing turnover to 19%.
- Correlation with the existing book is highest against the leverage alpha (0.67) — value and low-leverage share a "cheap, safe" factor — but it stayed under the 0.7 gate.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | −0.60 | −0.22 | −2.7% | 20% |
| 2020 | train | −0.12 | −0.03 | −1.3% | 19% |
| 2021 | train | 2.67 | 3.53 | 30.8% | 18% |
| 2022 | train | 2.58 | 2.91 | 22.8% | 18% |
| 2023 | **test** | 1.34 | 0.82 | 7.1% | 19% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| np63opO3 | 0.67 |
| QPWO5rlr | 0.49 |
| qM50OQlO | 0.15 |
| akRolgLR | 0.12 |
| legrkV87 | −0.05 |

## Variants tested the same day

| Variant | Sharpe | Fitness | TO | Outcome |
|---|---|---|---|---|
| `rank(assets / cap)` alone | 0.86 | 0.77 | 2.4% | Sharpe |
| `rank(sales / assets)` alone | 0.91 | 0.70 | 1.9% | Sharpe |
| `rank(assets / cap) + rank(sales / assets)` | 1.17 | 1.20 | 2.5% | Sharpe — fitness already fine |
| same two legs, **Industry** neutralization | 1.05 | — | 2.2% | worse than Subindustry |
| `rank(assets / cap) + rank(volume ratio)` | 1.12 | 0.75 | 20% | turnover kills fitness |
| **three legs (this alpha)** | **1.34** | **1.05** | 18.7% | **submitted** |
| `rank(sales / cap)` (the product form) | 1.09 | 1.07 | 2.2% | Sharpe — see QPWO5rlr |

## Risks / what to watch

- 2019–2020 were negative; the alpha lives on 2021–2023 (the value regime). A growth-led market would hurt it.
- 0.67 self-correlation with the leverage alpha leaves almost no room: another value-flavoured alpha will be blocked unless its value weight is small (see how QPWO5rlr had to be tuned).
