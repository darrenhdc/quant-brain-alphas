# np63opO3 — low-leverage premium

| | |
|---|---|
| Submitted | 2026-11-28 17:21 EST (day 1) |
| Settings | USA · D1 · TOP3000 · Subindustry · **Decay 0** · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.55** · Fitness **1.28** · Turnover **1.8%** · Returns 8.5% · Max DD 6.1% |
| Test 2023 | Sharpe **−0.48** · Fitness −0.19 · Returns −2.0% |
| Self-correlation | 0.00 |

```fastexpr
rank(-equity / assets)
```

## Hypothesis

Within a subindustry, firms with a lower equity-to-assets ratio (more leverage) earn higher book returns but carry more financial risk; the market tends to overpay for that leverage. Going **long low-leverage / short high-leverage** is a conservative tilt that should pay as a slow premium.

## Why it works (plain language)

- `equity / assets` is the accounting leverage ratio; `-rank(...)` flips it so the least-levered names get the highest weight.
- Because leverage is stable, turnover is tiny (1.8%) — Fitness benefits from `sqrt(returns / max(turnover, 0.125))` with the denominator floored at 12.5%.
- Essentially uncorrelated with every price-based alpha (−0.14 vs the intraday reversal, 0.14 vs the combination alpha).

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 2.27 | 1.71 | 7.1% | 2.1% |
| 2020 | train | 2.07 | 2.08 | 12.7% | 1.8% |
| 2021 | train | 2.36 | 2.51 | 14.2% | 1.9% |
| 2022 | train | 1.52 | 1.41 | 10.8% | 1.6% |
| 2023 | **test** | −0.50 | −0.20 | −2.1% | 1.5% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| kq8PazdP | −0.14 |
| qM50OQlO | 0.14 |

## Risks / what to watch

- **2023 is negative.** The 2022–2023 regime (rising rates, junk/levered rally) hurt the low-leverage tilt. The platform's checks are IS-based, so it passed, but the test period is a warning.
- Very low turnover means the position set is sticky; if the regime stays hostile, it bleeds slowly.
