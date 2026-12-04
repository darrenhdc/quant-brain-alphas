# 1YGR3w9Q — overnight/daytime tug-of-war + contrarian composite score (decayed)

| | |
|---|---|
| Submitted | 2026-12-03 21:55 EST (10:55 HKT 12-04) |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.35** · Fitness **1.03** · Turnover 10.5% · Returns 7.3% · Max DD 11.1% |
| Test 2023 | Sharpe 0.52 · Fitness 0.22 · Returns 2.2% |
| Self-correlation | **0.68** max (vs QPWO5rlr) — 0.51 vs np63opO3 · 0.50 vs P0PAP6qq · 0.45 vs qM50OQlO · 0.40 vs 9qG8KjWr |

```fastexpr
ts_decay_linear(
    rank(ts_mean(((sign(open - ts_delay(close, 1)) + 1) / 2) * ((1 - sign(close - open)) / 2), 21)
      / ts_mean(((sign(open - ts_delay(close, 1)) + 1) / 2) * ((1 - sign(close - open)) / 2), 252))
  + rank(-composite_factor_score_derivative)
, 5)
```

## Hypothesis

Two drivers that are neither value, nor short-horizon price reversal, nor options, nor news — the four families already in the book:

1. **Tug-of-war intensity** (Akbas, Boehmer, Jiang & Koch 2022). The indicator is 1 on days with a positive overnight gap *and* a negative intraday return — retail optimism at the open that daytime arbitrageurs fade. Its 21-day frequency, scaled by the stock's own 252-day frequency, is the paper's AB_NR; a higher abnormal frequency predicts higher future returns. Standalone: **1.18 / 0.68** at 12.9% turnover (`wpNAA2P6`) — real Sharpe, too little return for Fitness alone.
2. **Contrarian composite score** (`-composite_factor_score_derivative`, model16). The vendor's "momentum score based on analyst revisions" loses money in 2019–2023 (−0.89 at 3% turnover), so its negation — long the names the score dislikes — is a +0.89 slow leg. It is the same driver as the other model16 flips (±0.87) and is used here once.

Each leg alone fails Fitness; together the Sharpe diversifies to 1.35 while turnover stays at 10.5% and returns reach 7.3% (1.35 × √(0.073/0.125) ≈ 1.03). The 5-day `ts_decay_linear` keeps the fast tug-of-war leg from dominating turnover.

## Why it works (plain language)

- The tug-of-war leg is a *behavioural frequency* signal — how often a stock's open gets faded intraday — not a magnitude, so it does not collide with the 3-day intraday reversal (kq8PazdP) or the 5-day reversal (legrkV87); correlations with those are below 0.4.
- The composite flip is a 12-month price-momentum reversal in disguise; its 0.68 correlation with QPWO5rlr (EPS level + sales yield) is the binding one — value and beaten-down momentum overlap — and it is the number to watch for any future momentum-reversal candidate.
- Weighting the two legs 1:1 and decaying 5 days was the first construction tried; it passed every check on the first run.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 2.50 | 1.85 | 6.9% | 10.8% |
| 2020 | train | −0.31 | −0.11 | −1.7% | 10.3% |
| 2021 | train | 2.10 | 2.29 | 14.8% | 10.5% |
| 2022 | train | 2.00 | 2.05 | 13.1% | 10.5% |
| 2023 | **test** | 0.52 | 0.22 | 2.2% | 10.5% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| QPWO5rlr | 0.68 |
| np63opO3 | 0.51 |
| P0PAP6qq | 0.50 |
| qM50OQlO | 0.45 |
| 9qG8KjWr | 0.40 |

## Variants tested the same day

| Variant | Sharpe | Fitness | TO | Result |
|---|---|---|---|---|
| tug-of-war alone (`wpNAA2P6`) | 1.18 | 0.68 | 12.9% | returns 4.3% — Fitness |
| composite flip + EPS-z (12-03) | 0.90 | 0.67 | 4.7% | the two are positively correlated; sum is weaker |
| tug-of-war + 5-day reversal (`rK0waj3m`) | 1.17 | 0.74 | 21.7% | Fitness; also a reversal-family collision risk |
| **tug-of-war + composite flip, decay 5 (this alpha)** | **1.35** | **1.03** | 10.5% | **8/8 → submitted** |

## Risks / what to watch

- 2020 is negative (−0.31) and 2023 is weak (0.52): the alpha lives on 2019, 2021, 2022 — years when momentum reversal and intraday fading both worked.
- 0.68 against QPWO5rlr leaves almost no room: the next momentum-reversal or behavioural-microstructure candidate will probably be blocked by this alpha or by QPWO5rlr.
- Max drawdown 11.1% is the highest in the book apart from the two reversal alphas.
