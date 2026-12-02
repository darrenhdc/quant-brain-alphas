# Platform quirks and engineering lessons

Collected while running ~45 simulations through the BRAIN web UI. All verified unless marked.

## Submission mechanics

1. **"Submit Alpha" stays disabled until "Show test period" is clicked.** Not the tutorial, not the agreement, not self-correlation — just that button.
2. **Tutorial mode locks the submit buttons.** If a "Tutorial mode on" banner is present and the task is not met, Check Submission / Submit Alpha stay disabled. "Exit tutorial mode" needs a confirmation and can be re-entered any time.
3. **Enabled buttons = pre-check passed.** The platform's "IS" figures (shown after "Show test period") are what the checks use; the numbers shown before can differ (e.g. 1.27 / 1.16 before vs 1.15 / 0.97 after).
4. **Pre-checks are IS-based.** A negative test-period Sharpe does not block submission.
5. Self-correlation is reported as `is.selfCorrelation` after submission; it equals the max daily-PnL correlation with your prior alphas.

## Simulation

6. **Concurrency ≈ 3.** Extra queued simulations are silently dropped (no alpha created).
7. **Same formula → same alpha ID.** Re-running an identical expression (even `3` vs `3.0`) reuses the existing alpha instead of creating a new one.
8. **Invalid operators fail quietly in the UI.** `ts_std` is not an operator — it is `ts_std_dev`. The error only appears in the CODE view ("Attempted to use inaccessible or unknown operator"). Non-MATRIX data fields (many `anl4_*`) also fail silently — check field type in the Data Explorer first.
9. **Changing settings per tab:** Settings → Universe / Neutralization / Decay → **Apply** (there are two "Apply" buttons on the page; the settings panel one is the right one). "Save as Default" persists across tabs.
10. **Route guard:** the simulate page blocks `goto` to other URLs (ERR_ABORTED). Open a new tab for API reads.
11. **Session token expires after a few hours.** The page still renders, but simulation calls fail with "不正确的身份认证信息" (incorrect authentication). Re-login fixes it; `/login` redirects back while the web session is alive, so use User menu → Log out.

## Automation notes

12. `setValue` on a non-empty expression editor **appends**; use select-all + type to replace.
13. API JSON pages need ~3.5 s before `innerText` returns the full body; retry if `records.length` is small.
14. Useful read-only endpoints (own session): `/users/self/alphas?status=ACTIVE`, `/alphas/{id}`, `/alphas/{id}/recordsets/pnl`, `/alphas/{id}/recordsets/yearly-stats`.

## Process

15. BRAIN day = EST. 13:00 HKT boundary; scores post at 16:00 HKT.
16. Compute self-correlation **before** simulating more variants of a family — it is the binding constraint, not Sharpe.
17. Keep decay at 4 (the first three alphas went out with decay 0).
18. **Self-correlation detail is only in the API.** The UI shows just "7 PASS / 1 FAIL"; `GET /alphas/{id}/correlations/self` (after Check Submission, allow ~10 s, retry while `records` is empty) lists every prior alpha with its correlation — this is how you learn *which* alpha blocks you and by how much (e.g. 0.7202 vs 0.7).
19. **A result tab needs "Show test period" before Check Submission appears.** On a freshly opened simulation tab the button is missing/disabled until the test period is shown and the IS figures are rendered.
20. **Tab label `Simulation N M`:** the second number appears only once the sim has produced an alpha ID. A tab sitting at 15% without it for >10 s is either queued behind the 3-concurrency limit or silently dropped — check the Unsubmitted list before re-running.
21. **News-derived MATRIX fields are event-sparse.** `news_short_interest` (short shares / shares out) is published on news days only, so `rank()` of it flips daily → 100% turnover, Sharpe ±1. Treat any `news*` field as a vector/event field until proven otherwise.
22. **Fitness is strictly > 1.0 and the UI rounds.** 0.995 displays as 0.99 or 1.00 and fails either way; leave margin (aim for ≥ 1.05) before Check Submission.
