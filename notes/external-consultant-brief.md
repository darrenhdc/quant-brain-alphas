# External consultant brief — new alpha constructions for a crowded WorldQuant BRAIN book

*Prepared 2026-12-03. Paste this whole document to the consultant model. Sections 0–8 are context; section 9 is the ask.*

## 0. Your task

You are advising a quantitative researcher on WorldQuant BRAIN whose personal book of submitted alphas has become **crowded**: every new candidate that passes the performance checks now fails the **self-correlation check** against alphas already in the book. We need **genuinely new alpha constructions** — formulas in BRAIN's Fast Expression language — that can pass all eight platform checks simultaneously, and we need your reasoning about *why* each one should be uncorrelated with the existing book.

We will simulate every idea you propose, so please only propose constructions that can be written with the **datasets, fields and operators listed in sections 4–6**. For each idea, state the formula, the economic rationale, the expected turnover bucket and expected annualised return, the book alpha it is *most* likely to correlate with and why that correlation should stay below 0.7, and the main risk. Rank the ideas by your probability of passing.

## 1. Platform rules (the eight checks an alpha must pass)

Simulation settings used throughout: **USA · Delay 1 · TOP3000 · Neutralization Subindustry · Decay 4 · Truncation 0.08 · IS period 2019-01 → 2023-12 with a 1-year held-out test (2023) · book size $20M · long/short dollar-neutral within each subindustry**.

| Check | Rule |
|---|---|
| LOW_SHARPE | IS Sharpe ≥ 1.25 (2019–2023, platform-computed) |
| LOW_FITNESS | **Fitness strictly > 1.0** (a displayed 1.00 fails) |
| TURNOVER | 1% ≤ daily turnover ≤ 70% |
| LOW_SUB_UNIVERSE_SHARPE | Sharpe on a sub-universe (TOP1000-ish) above a threshold (~0.6–0.8 of IS Sharpe) |
| CONCENTRATED_WEIGHT | no single name dominates the book |
| **SELF_CORRELATION** | **max daily-PnL correlation with every alpha already submitted by this user < 0.7** ← the binding constraint |
| MATCHES_COMPETITION | eligible for the Challenge |

**Fitness = Sharpe × √( |annualised returns| / max(turnover, 0.125) ).** This is the hardest gate. Consequences:

- At turnover ≤ 12.5% a 1.25-Sharpe alpha needs **annualised returns ≥ 8%**; a 1.5-Sharpe alpha needs ≥ 5.6%.
- At turnover 25% a 1.25-Sharpe alpha needs returns ≥ 20%; at 50%, ≥ 40%.
- So viable alphas are either *slow and strong* (≤ 12.5% turnover, ≥ 8% returns) or *fast with very high returns* (reversal-type, 18–20% returns at 40–50% turnover). Mid-turnover combos with 5–7% returns fail.

Scores: daily cap 2,000 points; levels Bronze 1,000 / Silver 5,000 / Gold 10,000. Only 1–2 alphas per day are worth submitting (quality factor is the day's average). The account is at 6,000 (Silver).

## 2. What is already in the book (the correlation wall)

Eight submitted alphas. Any new alpha must have daily-PnL correlation < 0.7 with **each** of them.

| ID | Fast Expression | Sharpe | Fitness | TO | Returns | Driver |
|---|---|---|---|---|---|---|
| legrkV87 | `trade_when(volume > adv20, -ts_delta(close, 5) / ts_delay(close, 5), -1)` | 1.58 | 1.15 | 38% | 20.1% | 5-day reversal, gated on volume |
| np63opO3 | `rank(-equity / assets)` | 1.55 | 1.28 | 1.8% | 8.5% | low leverage |
| akRolgLR | `ts_rank(operating_income / cap, 250)` | 1.42 | 1.06 | 13% | 7.3% | earnings-yield vs own history |
| kq8PazdP | `rank(-ts_mean(close / open - 1, 3))` | 1.80 | 1.07 | 52% | 18.4% | 3-day intraday reversal |
| qM50OQlO | `rank(-ts_corr(close, volume, 20)) + rank(-ts_mean(abs(returns), 60) / adv20)` | 1.43 | 1.02 | 14% | 7.3% | price–volume corr + Amihud illiquidity |
| 9qG8KjWr | `rank(assets / cap) + rank(sales / assets) + rank(ts_mean(volume, 5) / ts_mean(volume, 60))` | 1.34 | 1.05 | 19% | 11.5% | book-to-market + asset turnover + 5d/60d volume ratio |
| QPWO5rlr | `rank(ts_zscore(anl4_afv4_eps_mean, 250)) + 0.6 * rank(sales / cap)` | 1.55 | 1.35 | 4% | 9.4% | consensus-EPS level vs own 1y history + sales yield |
| RR59Pqkn | `ts_decay_linear(0.5 * rank(-close / ts_delay(close, 750)) + rank(ts_zscore(anl4_afv4_eps_mean, 250)) + trade_when(abs(ts_mean(mean_event_sentiment_score, 5)) > 0.15, -rank(ts_mean(mean_event_sentiment_score, 5)), -1), 5)` | 1.59 | 1.09 | 16% | 7.5% | 3-year reversal + EPS level + gated 5-day news-sentiment reversal, decayed 5d |

**Observed self-correlation matrix (daily PnL):** 9qG8KjWr–np63opO3 **0.67** · kq8PazdP–legrkV87 0.57 · QPWO5rlr–np63opO3 0.58 · QPWO5rlr–akRolgLR 0.54 · QPWO5rlr–9qG8KjWr 0.49 · RR59Pqkn–9qG8KjWr 0.36 · qM50OQlO–legrkV87 0.23 · everything else < 0.3.

**Blocked candidates that passed all performance checks but died on SELF_CORRELATION** — this is the wall you must help us get around:

| Formula | Sharpe / Fitness | Correlated with |
|---|---|---|
| `rank(ts_zscore(anl4_afv4_eps_mean, 250)) + rank(sales / cap)` | 1.60 / 1.51 | np63opO3 0.72, 9qG8KjWr 0.72 |
| `ts_decay_linear(rank(cashflow_op / cap) + rank(ts_zscore(anl4_afv4_eps_mean, 250)) + gate_news, 5)` | 1.51 / 1.21 | 9qG8KjWr 0.75, QPWO5rlr 0.72, np63opO3 0.69 |
| `ts_decay_linear(rank(ebitda / cap) + rank(ts_zscore(anl4_afv4_eps_mean, 250)) + gate_news, 5)` | 1.48 / 1.22 | 9qG8KjWr 0.77, np63opO3 0.72, QPWO5rlr 0.70 |
| `ts_decay_linear(rank(sales / cap) + rank(sales / assets) + gate_news, 5)` | 1.25 / 1.09 | 9qG8KjWr 0.87 |

(gate_news = the `trade_when(abs(ts_mean(mean_event_sentiment_score, 5)) > 0.15, -rank(ts_mean(mean_event_sentiment_score, 5)), -1)` leg from RR59Pqkn.)

**Diagnosis:** four of the eight book alphas (np63opO3, akRolgLR, 9qG8KjWr, QPWO5rlr) load on one "cheap quality" factor (value / low leverage / profitability yield). Any value-flavoured candidate lands at 0.69–0.87 against one of them. The two reversal alphas close the short-horizon reversal family (variants correlate 0.74–0.97 with each other). RR59Pqkn now occupies the only non-value slow combination we found (3y reversal + EPS level + news). **New alphas must avoid: value ratios (B/M, sales/cap, cash-flow or EBITDA yield), leverage, asset turnover, EPS-level z-scores, 3-year reversal, 5-day/intraday reversal, Amihud, price–volume correlation, volume ratio, and news-sentiment reversal — or reuse at most one of them with two genuinely new legs.**

## 3. The one construction lever that worked

`trade_when` hold-gating plus a short `ts_decay_linear`: a fast, noisy leg (5-day news-sentiment reversal: 0.47 Sharpe at 29% turnover) was turned into a usable leg (≈0.6 at ~16–22%) by updating it only when |5-day mean sentiment| > 0.15 and otherwise holding yesterday's value, then decaying the summed alpha 5 days. Gating cut turnover without cutting returns; smoothing alone did not. If you propose fast legs, assume we can apply this lever — but note it does not change *what* the leg correlates with.

## 4. Datasets and fields available on this account (USA · D1 · TOP3000)

Only **USA** region is unlocked (EUR/ASI/GLB need consultant status). Universes available: TOP3000, TOP1000, TOP500/SP500, TOP200, TOPSP500 — changing universe does **not** decouple a signal from its own twin (same formula on TOP1000 correlated 0.74–0.91 with its TOP3000 version). Delay 0 is not available.

| Dataset | Fields (MATRIX unless noted) | Notes |
|---|---|---|
| pv1 — Price Volume | `open, high, low, close, volume, vwap, returns, adv20, cap, sharesout, dividend, split` | fully mined |
| fundamental6 — Company Fundamentals | `assets, liabilities, equity, sales, cogs, income, cashflow_op, debt, cash, ebitda, operating_income, enterprise_value, …` (886 fields; quarterly, forward-filled daily) | value ratios mined; most quality/investment ratios tested weak |
| fundamental2 — Report Footnotes | `allocated_sbp_expense_total, unrecognized_compensation_cost_nonvested_awards, incremental_shares_sbp_arrangements, goodwill…` (766 fields, coverage ~0.4–0.86) | only SBC tested (0.15) |
| analyst4 — Analyst Estimates | `anl4_afv4_eps_mean` (1.00), `anl4_fs_detail_estimates_advanced_af_nd_netprofit_mean` (0.96), `…_ebitda_mean` (0.80), `…_ebit_mean` (0.93), `anl4_fs_detail_estimates_basic_af_v4_nd_sales_mean`, `est_shequity` (0.76), `anl4_fs_detail_estimate_1qf_v4_nd_capex_mean` (0.64), actuals (`ebitda_reported_value`, `anl4_fs_actuals_advanced_qf_nd_ebitda_value`…), guidance (`…_maxguidance / minguidance`), counts (`…_number`); VECTOR: `anl4_buy, anl4_total_rec, anl4_mark, anl4_under, anl4_hold` (0.62) | EPS level z is the only leg that works; revisions, counts, dispersion, recommendations, netprofit/EBITDA/capex/equity levels all tested |
| news18 — Ravenpack | daily MATRIX means (coverage 1.00): `mean_event_sentiment_score, mean_composite_sentiment_score, mean_news_impact_projection, mean_event_novelty_score, mean_entity_relevance_score, mean_earnings_evaluation_sentiment, mean_merger_acquisition_sentiment`; category scores (0.50): `rp_css_*`, `rp_ess_*`, `rp_nip_*` for earnings, ratings, price target (ptg), insider, mna, dividends, revenue…; VECTOR story-level `nws18_ssc / qep / qcm`, `nws18_ghc_lna` (change in analyst recommendation) | ESS 5d reversal is in the book; novelty/relevance as *gates or weights* untested |
| news12 — US News | `news_short_interest` (event-sparse, 100% turnover) + 875 VECTOR fields that are price/volume derivatives extracted from news releases | effectively PV data |
| option8 — Volatility | `implied_volatility_mean_{10..1080}`, call/put IVs, `implied_volatility_mean_skew_*`, historical vol | IV/RV, skew, term structure all negative |
| option9 — Options Analytics | `pcr_oi_{10..1080, all}`, `pcr_vol_*`, `forward_price_*`, `call/put/option_breakeven_*` (coverage 0.98) | PCR level 0.26; forward premium 0.16; **changes** in PCR untested |
| model51 — Risk | beta, `unsystematic_risk_last_60_days`, correlation metrics | beta 0.30, idio vol 0.08 |
| model16 — Scores | `composite_factor_score_*` | −0.89 |
| socialmedia12 / socialmedia8 | `scl12_sentiment, snt_value, snt_buzz`; 4 S-factor fields | all negative |

## 5. Operators (confirmed available)

Arithmetic, `rank`, `ts_rank, ts_zscore, ts_mean, ts_delta, ts_delay, ts_corr, ts_covariance, ts_std_dev, ts_decay_linear, ts_sum, ts_scale, ts_regression, ts_quantile, ts_arg_max, ts_arg_min, ts_av_diff, ts_backfill, ts_count_nans, ts_product, ts_step`, `trade_when(trigger, alpha, exit)`, `abs`, `log`, `sign`, `if_else` (verify), `vec_avg, vec_sum` for VECTOR fields (other `vec_*` likely available — verify), `group_*` operators (verify). **Not available:** `ts_max, ts_min, ts_skewness, ts_variance, ts_std` (use `ts_std_dev`), `delta` (use `x − ts_delay(x, N)` or `ts_delta`).

Unknown field names fail silently (no alpha ID, error only in the CODE panel), so please use the exact ids above or flag when you are unsure.

## 6. What has already been tested and failed (Sharpe / Fitness — do not re-propose)

**Price–volume (TOP3000, Subindustry):** 1-day intraday reversal 1.88/0.90 · close-vs-VWAP 1.89/0.79 · range position 1.63/0.76 · 10-day reversal 0.67 · 20/60/120-day reversal 0.76/0.61/0.35 · 3-year reversal alone 0.88/0.76 · 2-year reversal in a combo 0.99 · 12-1 momentum 0.08 · low volatility 0.22–0.24 · beta 0.30 · idiosyncratic vol 0.08 · 5d/60d volume ratio 0.90/0.38 (in book as a leg) · volume stability 0.51 · volume–volatility corr −0.25 · overnight gap 0.17 · forward premium 0.16 · IV/RV −0.54 · IV skew −0.45 · IV term 0.11 · PCR level 0.26 · share turnover/size −0.13.
**Fundamentals:** gross profit/assets 0.47 · asset growth 0.19 · accruals 0.34 · earnings momentum 0.28 · ROA 0.20 · net issuance 0.51 · SBC 0.15 · book-to-market 0.86/0.77 · asset turnover 0.91/0.70 · sales yield 1.09/1.07 · cash-flow yield 0.78/0.65 · EBITDA yield 0.76/0.68 · ts_rank(B/M) 0.32 · B/M + turnover 1.17/1.20 · same with Industry neutralization 1.05.
**Analyst:** EPS revision 63d 0.54, 21d −0.08 · analyst count change −0.16 · EPS dispersion −0.16 · EPS level z 0.84 · sales revision 0.27 · recommendation share −0.43 (185% TO) · consensus score −0.15 · netprofit/EBITDA/capex/equity level z substituted into the RR59Pqkn skeleton: 1.35/0.89, 1.14/0.59, 0.65/0.43, 0.94/0.51.
**News/social/model:** ESS 20d momentum 0.14 · 5d reversal 0.47 · 10d reversal 0.42 · NIP 0.11 · story-level sentiment 0.11 · price-target news −0.06 · `news_short_interest` −1.16 (100% TO) · social sentiment −0.45/−0.32/−0.07 · composite score −0.89.
**Combos:** news reversal + asset turnover 1.15/0.53 (26% TO) · + volume ratio 0.81/0.32 · + 0.6×sales yield 0.83/0.42 · gated versions 1.36/0.74, 1.32/0.80, 1.24/0.91 · value + EPS-z + news 1.51–1.60 (blocked by self-correlation, see §2) · Amihud + 3y reversal 1.17/0.99 · pv-corr + Amihud + 3y reversal 1.24/0.99.

## 7. Account-level diagnosis

1. Every dataset has been mined for single legs; the only legs with Sharpe ≥ 0.8 are already in the book. Non-book legs top out at ~0.9 (volume ratio), ~0.88 (3y reversal), ~0.78–0.76 (cash-flow/EBITDA yield).
2. Combos of sub-1.0 legs reach 1.25 only by stacking crowded drivers; decoupling any driver drops Sharpe to 1.1–1.2 or Fitness below 1.0.
3. The fitness arithmetic forbids "diversified but low-return" alphas: 0.5-Sharpe legs with 3–5% returns cannot be summed into a passing alpha at 15–25% turnover.

## 8. What we will do with your answer

We will (a) check every field id against the data catalog, (b) simulate each formula on the settings in §1 (plus a decay-10 variant if turnover is high), (c) run the platform's Check Submission for the 8 checks, (d) report back the actual Sharpe/Fitness/turnover and the full self-correlation vector against the eight book alphas, so you can iterate. Ideas that fail the Fitness arithmetic by construction (e.g. a 20%-turnover alpha built from 4%-return legs) will be skipped unless you explain why the returns should be higher than the legs suggest.

## 9. The ask

1. **Propose 8–10 new alpha constructions**, ranked by probability of passing all eight checks. For each: (i) exact Fast Expression formula using only §4 fields and §5 operators; (ii) economic rationale in two or three sentences; (iii) expected turnover bucket and expected annualised return, with the Fitness arithmetic checked against §1; (iv) the book alpha(s) it is closest to and why daily-PnL correlation should stay < 0.7; (v) the main risk / what would make you abandon it.
2. **At least three of the ideas must be structurally new** — not value, not short-horizon reversal, not Amihud/pv-corr, not EPS-level, not news-sentiment reversal. Use under-exploited corners of the data: Ravenpack novelty/relevance as gates or weights, option9 *changes* in put/call positioning, analyst guidance and actuals (surprise constructions), fundamental2 footnotes beyond SBC, news18 category-level sentiments (ratings, price target, insider, M&A), or interaction/conditional constructions (`trade_when`, `if_else`, cross-sectional group operations) that create a *different* return driver from the same field.
3. **Answer the meta-question:** given a book that already occupies the cheap-quality factor and the reversal family, what *strategy* maximises the chance of a ninth uncorrelated alpha — orthogonalisation (e.g. cross-sectional regression of a signal on the crowded factor), conditional alphas, a different neutralization (Sector/Industry/Market) or universe, or something else? Be concrete about which book alpha each idea could collide with.
4. **Flag data needs.** If an idea needs a field or operator not in §4–5, say so explicitly; do not assume it exists.
5. If you have web access, you may check recent (2020–2025) published anomalies for ideas not yet crowded on BRAIN — cite the paper — but still express each as a Fast Expression formula with the available fields.

Be concrete and quantitative. We would rather have five well-argued formulas than twenty generic factor names.
