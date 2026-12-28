# Methodological decisions and potential biases

- Defined Erasmus academic window 2026-02-18 through 2026-06-28 inclusive; no estimates of a full month from partial months.
- Amounts are *account-recorded TRY*, not original transaction currency and not inflation-adjusted.
- Only withdrawals labeled Include (non-fees) count as provisional expenses. Taxes/FX fees are reported separately, not double-counted with purchases.
- Cash withdrawals excluded to avoid assuming cash withdrawn was fully spent. Incoming transfers and card payments excluded as movements, not consumer purchases.
- Unclassified outflows and broad Other card purchases retained after user confirmation that most unclear entries represent genuine spend; **the exact category of each was not confirmed**.
- Not randomized; exploratory p-values are sensitive to temporal dependence, days with zero transactions, fees, and large travel purchases.
- Category concentration is not reliable until uncertain categories are manually reviewed. Use the aggregate summary to inform which categories need better review.

## User-reported shared meal assumption
- Source: **only my own** Akbank account transactions.
- Eligible: strictly > TRY 1,000, `Restaurants & cafés`, `Card / purchase`, `Include`, inside academic dates.
- Assign 50% to own dining and 50% to an unverified shared-payment/settlement proxy.
- No effect on total money paid; category reattribution only. This is not a verified debt ledger.
- Threshold sensitivity (0, 500, 1000, 1500, 2000 TRY) demonstrates dependency on subjective cutoff.
- Friend-owned financial statements and individual transaction details are excluded from the course dataset and public release. No accommodation values from their statements are integrated into `results_summary.json`.