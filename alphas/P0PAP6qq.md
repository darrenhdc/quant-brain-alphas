# P0PAP6qq — option volatility risk premium + call–put implied-vol spread (two option legs)

| | |
|---|---|
| Submitted | 2026-12-03 03:27 EST (16:27 HKT) |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.80** · Fitness **1.07** · Turnover 23.2% · Returns 8.2% · Max DD 6.2% |
| Test 2023 | Sharpe 1.22 · Fitness 0.53 · Returns 4.2% |
| Self-correlation | **0.53** max (vs 9qG8KjWr) — 0.50 vs QPWO5rlr · 0.49 vs np63opO3 · 0.29 vs akRolgLR · 0.20 vs qM50OQlO |

```fastexpr
rank(ts_backfill(implied_volatility_mean_120, 20) / ts_backfill(parkinson_volatility_120, 20))
+ rank(ts_mean(implied_volatility_call_30 - implied_volatility_put_30, 5))
```

## Hypothesis

By 12-03 the book's value budget was exhausted and the non-value skeleton (RR59Pqkn) had no uncorrelated neighbours. A review of the account's datasets pointed at the two option datasets as the only large family never mined beyond implied-volatility level and skew. Two constructions from the option literature were screened:

1. **Volatility risk premium** (Bali & Hovakimian 2009): the ratio of 120-day ATM implied volatility to 120-day Parkinson (high–low) realized volatility. High IV relative to recent realized vol = expensive options = rich premium; long the name (the literature finds high IV/RV predicts positive returns). Standalone **1.41 / 0.88** at 19.7% turnover (`KPV2GJZj`) — the strongest single leg found in the project, from a dataset with no footprint in the book.
2. **Call–put implied-volatility spread** (Cremers & Weinbaum 2010; An, Ang, Bali & Cakici 2014): when call IV exceeds put IV, option traders are positioned bullish; the stock tends to outperform. Standalone **1.61 / 0.73** at 25.5% turnover with only 4.3% drawdown (`3qG29266`).

Neither passes Fitness alone (turnover 20–25% with 5–8% returns), but the two drivers are different — a premium vs. a directional positioning signal — so their rank-sum diversifies up to 1.80 while turnover stays at 23%.

## Why it works (plain language)

- **Two different option signals, same dataset.** VRP is a level signal (how expensive vol is vs. realized); the call–put spread is a slope/skew signal (which side traders are paying up for). Their PnLs are only weakly related, so the sum keeps both Sharpes.
- **`ts_backfill` was necessary, not cosmetic.** Without it, the IV/Parkinson leg dropped names whenever either field had a gap; on thin days a handful of names carried the whole book and the platform's CONCENTRATED_WEIGHT check failed (max weight 0.16 vs limit 0.10) — under Subindustry, Sector, Market neutralization and on TOP1000 alike. Backfilling 20 days keeps every optionable name in the book every day; the check passes and Sharpe rose to 1.80.
- **Fitness clears because the VRP leg carries returns (8–9%)** and the spread leg carries Sharpe with low drawdown: 1.80 × √(0.082 / 0.232) ≈ 1.07.
- **Correlation with the book is 0.49–0.53 against the three value alphas** — expensive-volatility names overlap with cheap names — but comfortably under the 0.7 gate, and near zero against the reversal and EPS-level alphas.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 1.51 | 0.64 | 3.7% | 20.9% |
| 2020 | train | 2.21 | 1.45 | 10.4% | 24.1% |
| 2021 | train | 1.66 | 1.07 | 9.5% | 22.8% |
| 2022 | train | 2.39 | 1.78 | 13.5% | 24.5% |
| 2023 | **test** | 1.25 | 0.53 | 4.2% | 23.8% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| 9qG8KjWr | 0.53 |
| QPWO5rlr | 0.50 |
| np63opO3 | 0.49 |
| akRolgLR | 0.29 |
| qM50OQlO | 0.20 |

## Variants tested the same day

| Variant | Sharpe | Fitness | TO | Result |
|---|---|---|---|---|
| VRP alone, IV120/Park120 (`KPV2GJZj`) | 1.41 | 0.88 | 19.7% | Fitness + CONCENTRATED_WEIGHT |
| VRP backfilled alone (`zqALdPzV`) | 1.27 | 0.86 | 14.6% | Fitness only (concentration fixed) |
| VRP, 180-day tenor (`E5m2l851`) | 1.33 | 0.82 | 19% | Fitness |
| VRP with 10-day decay (`LL827E2L`) | 1.21 | 0.88 | 12.7% | decay cuts Sharpe as fast as turnover |
| VRP as a difference, IV − RV (`QPWo0EqX`) | 0.76 | 0.39 | 19.7% | the ratio matters |
| call–put spread alone (`3qG29266`) | 1.61 | 0.73 | 25.5% | Fitness + sub-universe Sharpe |
| spread *change* (`N1K2Q2eq`) | 0.46 | 0.07 | 67% | dead |
| **VRP + spread, both raw (`GrQ7bXRZ`)** | **1.89** | **1.08** | 27.2% | CONCENTRATED_WEIGHT 0.16 — the near-miss |
| same, Market / Sector neutralized, TOP1000 (`2rG2jxew` / `0mGaYo18` / `E5m26omL`) | 1.56 / 1.74 / 1.44 | 1.03 / 1.10 / 0.90 | — | concentration persists; universe is not the fix |
| **VRP backfilled + spread (this alpha)** | **1.80** | **1.07** | 23.2% | **8/8 → submitted** |
| + 0.5 × contrarian composite score (`VkMRMEJ0`) | 1.64 | 1.06 | 22.3% | passes metrics; twin of this alpha |

## Risks / what to watch

- Test-year Fitness 0.53 (Sharpe 1.22): 2023 was the weakest year for both legs.
- ~0.5 correlation with the three value alphas means the "cheap quality" cluster has some exposure to expensive-volatility names; a future option alpha will likely be blocked by this one (VkMRMEJ0 already is).
- Optionable universe (~2,500 names) and thin early-sample coverage: the backfill is load-bearing — removing it reintroduces the concentration failure.
