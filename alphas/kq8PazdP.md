# kq8PazdP — 3-day intraday (open→close) reversal

| | |
|---|---|
| Submitted | 2026-11-30 01:04 EST |
| Settings | USA · D1 · TOP3000 · Subindustry · Decay 4 · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.80** · Fitness **1.07** · Turnover 52.5% · Returns 18.4% · Max DD 7.5% |
| Test 2023 | Sharpe **2.55** · Fitness 1.45 · Returns 17.4% · Max DD 3.0% |
| Self-correlation | 0.57 (vs legrkV87) |

```fastexpr
rank(-ts_mean(close / open - 1, 3))
```

## Hypothesis

The **intraday** component of returns (open → close) carries more retail/flow-driven overreaction than the overnight gap. Stocks that consistently ran up intraday over the last three sessions tend to give part of it back. Averaging over 3 days smooths single-day noise; decay 4 smooths the weights further.

## Why it works (plain language)

- `close / open - 1` isolates the intraday move and ignores the overnight gap (which behaves differently).
- `ts_mean(..., 3)` and `rank(-...)` → long the names with the weakest 3-day intraday performance, short the strongest, within subindustry.
- The signal is strong (Sharpe 1.8) but turns over 52% a day, which is what caps Fitness near 1.07 — the classic trade-off in reversal strategies.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 0.36 | 0.06 | 1.7% | 52% |
| 2020 | train | 2.93 | 2.18 | 29.5% | 53% |
| 2021 | train | 1.19 | 0.63 | 14.8% | 52% |
| 2022 | train | 2.10 | 1.57 | 29.5% | 53% |
| 2023 | **test** | 2.52 | 1.45 | 17.3% | 53% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| legrkV87 (5-day reversal) | 0.57 |
| np63opO3 | −0.14 |
| akRolgLR | −0.16 |
| qM50OQlO | 0.09 |

## How it was found

26 candidates across fundamentals, analyst, options, news and price-volume datasets were simulated on 2026-11-30; only this reversal family cleared Sharpe 1.5 (see [`research-log/2026-11-30.md`](../research-log/2026-11-30.md)). Equivalent-looking variants (VWAP-based, smoothed with `ts_decay_linear`) correlated 0.97 with this one and were rejected by the self-correlation gate.

## Risks / what to watch

- 2019 was almost flat (0.36): the signal needs volatility to feed on.
- Very high turnover → sensitive to transaction-cost assumptions; the platform's margin is ~0.7 bp per dollar traded.
- Test period (2023) was strong; the real test is the 2024+ out-of-sample period.
