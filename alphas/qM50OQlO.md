# qM50OQlO — price–volume correlation + Amihud illiquidity (combined)

| | |
|---|---|
| Submitted | 2026-11-30 21:46 EST |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.43** · Fitness **1.02** · Turnover 14.3% · Returns 7.3% · Max DD 6.1% |
| Test 2023 | Sharpe 0.70 · Fitness 0.32 · Returns 2.5% |
| Self-correlation | **0.25** (platform) — max 0.23 vs legrkV87 |

```fastexpr
rank(-ts_corr(close, volume, 20)) + rank(-ts_mean(abs(returns), 60) / adv20)
```

## Hypothesis

After one reversal alpha was submitted, every other reversal variant failed the 0.7 self-correlation gate. The way out was to build an alpha from **different return drivers**. Two non-reversal signals each scored Sharpe ≈ 1.0 on their own — too weak to submit — but they are nearly uncorrelated with each other and with the reversal family, so a rank-sum should diversify up to ≈ 1.4.

1. **Price–volume correlation** (`-ts_corr(close, volume, 20)`): stocks that rose on falling volume, or fell on rising volume, tend to mean-revert. Long negative-correlation names.
2. **Amihud illiquidity** (`-ts_mean(abs(returns), 60) / adv20`): price impact per dollar of volume. Long illiquid names (illiquidity premium), short liquid ones, within subindustry.

## Why it works (plain language)

- Each leg is rank-normalised before summing, so neither dominates by scale.
- Diversification: if two signals have Sharpe ~1.0 and correlation ~0, the equal-weighted combination has Sharpe ~1.4 — that is exactly what came out (1.43 platform, 1.58 in the pre-test view).
- Correlation with the existing book is low (0.09 vs the intraday reversal, 0.23 vs the 5-day reversal), which is why it passed where every reversal variant failed.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 1.21 | 0.65 | 4.1% | 14% |
| 2020 | train | 0.45 | 0.19 | 2.6% | 15% |
| 2021 | train | 2.23 | 2.14 | 13.0% | 14% |
| 2022 | train | 2.31 | 2.26 | 13.4% | 14% |
| 2023 | **test** | 0.59 | 0.25 | 2.5% | 14% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| kq8PazdP | 0.09 |
| legrkV87 | 0.23 |
| np63opO3 | 0.14 |
| akRolgLR | −0.07 |

## Variants tested the same day

| Variant | Sharpe | Fitness | Outcome |
|---|---|---|---|
| This alpha (2 legs) | 1.43 | 1.02 | **submitted** |
| + 3-year reversal as a third leg (`RR569gzn`) | 1.40 | 1.20 | held for the next BRAIN day (corr vs this one 0.445, so it is not blocked) |
| Amihud + 3-year reversal only (`P0PgYJEW`) | 1.17 | 0.99 | fails Fitness |

## Risks / what to watch

- 2020 and 2023 were weak for both legs; the alpha lives on 2021–2022.
- Test-period Sharpe 0.70 — the weakest 2023 of the five submitted alphas apart from the two negative fundamental ones.
