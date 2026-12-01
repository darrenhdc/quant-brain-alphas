# legrkV87 — 5-day reversal, gated on volume

| | |
|---|---|
| Submitted | 2026-11-28 17:15 EST (day 1, first alpha) |
| Settings | USA · D1 · TOP3000 · Subindustry · **Decay 0** · Truncation 0.08 · Test P1Y |
| IS 2019–2023 | Sharpe **1.58** · Fitness **1.15** · Turnover 38.1% · Returns 20.1% · Max DD 6.6% |
| Test 2023 | Sharpe 1.74 · Fitness 1.25 · Returns 19.3% |
| Self-correlation | 0.00 (no prior alphas) |

```fastexpr
trade_when(volume > adv20, -ts_delta(close, 5) / ts_delay(close, 5), -1)
```

## Hypothesis

Stocks that moved the most over the last week tend to partially revert, and the reversion is stronger when the move happened on **above-average volume** (a more emotional, liquidity-driven move). `trade_when` only holds the position on days where volume exceeds its 20-day average, and exits (`-1`) otherwise — this filters the signal and cuts turnover versus a raw 5-day reversal.

## Why it works (plain language)

- `-ts_delta(close, 5) / ts_delay(close, 5)` is the negative 5-day return: long last week's losers, short last week's winners, **within each subindustry** (neutralization), so it is a relative bet, not a market bet.
- The volume gate avoids trading on quiet days where the "reversal" is mostly noise.
- Turnover 38% — low enough for Fitness to clear 1.0 comfortably.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover |
|---|---|---|---|---|---|
| 2019 | train | 1.52 | 0.81 | 11.1% | 39% |
| 2020 | train | 2.16 | 1.81 | 27.1% | 38% |
| 2021 | train | 0.85 | 0.52 | 13.8% | 36% |
| 2022 | train | 2.04 | 1.78 | 30.1% | 40% |
| 2023 | **test** | 1.74 | 1.25 | 19.3% | 37% |

## Correlation with my other alphas

| vs | daily-PnL corr |
|---|---|
| kq8PazdP (3-day intraday reversal) | 0.57 |
| qM50OQlO (pv-corr + Amihud) | 0.23 |

## Risks / what to watch

- Submitted with **Decay 0** (before I set decay to 4), so daily positions are noisier than the later alphas.
- 2021 was weak (0.85): a strongly trending year is the natural enemy of short-term reversal.
- Out-of-sample (2024 →) checks are pending; this family is crowded, so OS decay is the main risk.
