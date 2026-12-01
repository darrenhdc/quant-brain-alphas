# How the WorldQuant Challenge is scored

Source: BRAIN Help Center — "What is the WorldQuant Challenge and how is it scored?", "Research Consultant", and the Challenge Guidelines (read 2026-11-30 / 12-01).

## Summary

- Score is based on the **quantity and quality of alphas submitted** (performance over the 5-year in-sample period).
- **Score is calculated per day (EST), not per alpha.** All alphas submitted in one day are pooled.
- **Daily maximum 2,000 points.** "Typically this involves submitting 1 to 2 alphas a day."
- No negative points; the score never decreases.
- Scores refresh **once a day at 03:00 EST** (= 16:00 HKT).
- Levels: **Bronze > 1,000 · Silver > 5,000 · Gold > 10,000.**
- Alphas submitted before the daily cap saturate count; a weak alpha lowers the day's quality factor (it is the **average** over the day's alphas).

## Daily score = f(quantity factor, quality factor), normalised

- **Quantity factor:** more alphas in the day → larger (capped at 2,000 anyway).
- **Quality factor:** average over the day's alphas. Depends on:
  - **Universe** — smaller universes score more
  - **Self-correlation** — lower is better
  - **Fitness** — higher is better
  - **Delay** — D1 contributes more than D0
- Both factors are normalised across all users who submitted that day, so the score is relative, not fixed.

## Research Consultant eligibility

- ≥ 10,000 points on the Challenge.
- Residency in one of the approved regions (Hong Kong is on the list). "No specific background required."
- Background check + consulting agreement + ID verification after reaching Gold.
- Compensation (official): up to **$120/day activity-based** and up to **$25,000/quarter performance-based** — so out-of-sample alpha quality matters more than the points after entry.

## Other relevant guidelines

- Scores of existing alphas can go up or stay the same weekly based on out-of-sample performance.
- The platform reserves the right to disqualify "noise" submitted to subvert scoring, and any sign of gaming/cheating.
- Each submitted alpha must be the participant's own original work (IP is assigned to WorldQuant under the User Agreement).

## Practical implications for this repo

1. Aim for **1–2 strong alphas per day**, never a weak third.
2. Prefer D1, smaller universes (for new signals), low self-correlation, high fitness.
3. Check the leaderboard at 16:00 HKT for the previous day's score.
