# akRolgLR — operating profitability vs. market cap (1-year time-series rank)

| | |
|---|---|
| Submitted | 2026-11-28 17:33 EST (day 1) |
| Settings | USA · D1 · TOP3000 · Subindustry · **Decay 0** · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.42** · Fitness **1.06** · Turnover 13.1% · Returns 7.3% · Max DD 6.6% |
| Test 2023 | Sharpe **−0.16** · Fitness −0.03 · Returns −0.6% |
| Self-correlation | 0.32 (platform) |

```fastexpr
ts_rank(operating_income / cap, 250)
```

## Hypothesis

Operating income relative to market capitalization is a "value + quality" measure: a company earning a lot per dollar of market value is cheap relative to its profitability. Instead of ranking across stocks (which mixes sectors), I rank each stock **against its own last year** — a time-series rank — so the signal is "this name is unusually profitable for its own history", which strips out persistent sector differences.

## Why it works (plain language)

- `operating_income / cap` is the earnings yield on operating profit.
- `ts_rank(..., 250)` maps the current value to its percentile within the trailing 250 trading days, per stock. High percentile → long.
- Turnover 13% because fundamentals update quarterly.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 2.79 | 1.90 | 6.1% | 13% |
| 2020 | train | 0.93 | 0.51 | 4.3% | 14% |
| 2021 | train | 2.34 | 2.14 | 11.5% | 14% |
| 2022 | train | 1.81 | 1.97 | 15.0% | 13% |
| 2023 | **test** | −0.01 | 0.00 | −0.03% | 12% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| kq8PazdP | −0.16 |
| qM50OQlO | −0.07 |

## Risks / what to watch

- Pro-cyclical: flat in 2020 (growth rally) and flat in 2023 (AI-led mega-cap rally). Fundamentals-based value signals struggled in this window; this one cleared the bar mainly on 2019, 2021 and 2022.
- Decay 0 at submission (see pitfalls).
