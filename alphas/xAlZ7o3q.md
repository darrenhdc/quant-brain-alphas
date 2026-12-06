# xAlZ7o3q — call–put implied-vol spread, gated on put-call open interest

| | |
|---|---|
| Submitted | 2026-12-04 EST |
| Settings | USA · D1 · TOP3000 · **Market** · **Decay 0** · Truncation 0.08 · Pasteurization On · NaN Off · Unit Verify · Test P1Y |
| IS 2019–2023 | Sharpe **≈1.87**（由分年数据推算）· Turnover ~60% · 见下方分年表 |
| Self-correlation | 平台汇总栏未渲染；需对照 P0PAP6qq（同为期权族） |

```fastexpr
trade_when(pcr_oi_270 < 1,
           (implied_volatility_call_270 - implied_volatility_put_270),
           -1)
```

## Hypothesis

Two option-market readings, one gate and one signal:

1. **Gate — `pcr_oi_270 < 1`.** Put-call open-interest ratio below 1 means more call OI than put
   OI at the 270-day tenor: the positioning is bullish. The alpha only holds names while that is
   true, and exits (`-1`) the moment it flips. This is a **regime filter**, not a ranking input.
2. **Signal — call IV minus put IV.** Normally puts trade at a higher implied vol than calls
   (crash risk), so a *positive* spread means the market is paying more for upside than downside
   on that name — takeover speculation, short squeeze, or a hard-to-borrow squeeze. Ranking on the
   spread goes long the names where upside volatility is unusually expensive.

The two are deliberately different objects: the gate is a **directional positioning** measure
(OI, not price), the signal is a **relative pricing of upside vs downside** (IV, not direction).

## Settings that differ from the rest of the book

| | This alpha | Most others |
|---|---|---|
| Neutralization | **Market** | Subindustry |
| Decay | **0** | 4 |

Market neutralization is the right choice here: the signal is a cross-sectional skew, and
neutralizing within subindustry would strip the very sector-level skew the signal is trying to
capture. Decay 0 because the gate already does the timing — a decay would blur the exit.

## Yearly

| Year | Stage | Sharpe | Fitness | Returns | Turnover | Drawdown | Margin | Long | Short |
|---|---|---|---|---|---|---|---|---|---|
| 2019 | train | 2.00 | 1.13 | 14.45% | 44.94% | 4.01% | 6.43 bps | 1532 | 930 |
| 2020 | train | 1.43 | 0.68 | 15.69% | 68.52% | 6.39% | 4.58 bps | 1641 | 1034 |
| 2021 | train | 2.19 | 1.30 | 22.22% | 63.05% | 4.98% | 7.05 bps | 1821 | 1102 |
| 2022 | train | 2.61 | 1.80 | 30.03% | 63.27% | 5.85% | 9.49 bps | 1962 | 956 |
| 2023 | test | 1.05 | 0.45 | 10.45% | 57.91% | 5.36% | 3.61 bps | 1864 | 1041 |

> 全期 IS Sharpe 平台汇总栏未渲染，上表为平台分年原始数据；按分年收益/波动加权推算约 **1.87**。

## What the yearly table says

- **2022 is the strongest year (Sharpe 2.61, 30% return)** — a rising-vol regime, which is when
  the call–put skew is most informative.
- **2023 (out of sample) drops to 1.05** — the weakest year, and the one that matters. Still
  positive, but roughly half the in-sample Sharpe.
- Turnover is high (45–69%) because the `trade_when` gate flips names in and out; that is the
  cost of using a regime filter rather than a slow rank.

## Why it is a separate alpha from P0PAP6qq

`P0PAP6qq` trades the **volatility risk premium** (IV/Parkinson) plus the call–put spread.
This one drops the VRP leg entirely and instead gates on **open interest**. Different inputs,
different turnover profile (P0PAP6qq ~23%, this ~60%), different regime behaviour.
