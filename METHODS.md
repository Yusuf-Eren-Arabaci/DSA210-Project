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
## Second-pass coding audit (28 Dec 2026)

- Revisited only the **owner's original Akbank descriptions locally**. A conservative list of recognizable merchant/transport/grocery/restaurant patterns reclassified **70** previously ambiguous entries; no names, identifiers, balances, raw descriptions, or transactions from the friend appear in public artifacts.
- Classification labels based on merchant names are **inferences** and may be wrong (a multi-purpose merchant, restaurant payment for a group, or booking platform may sell multiple products). They are marked as merchant-inferred in the **private** CSV. The uncertainty estimate of 32.28% is not an error bound.
- Because 6 additional bills now match a broad restaurant classification above TRY 1,000, the subjective half-share scenario increases from 3 to **9 bills**; the new TRY 9,955.94 estimate supersedes the old TRY 4,069.65 version. It is **not** a confirmed settlement.
- A single unclassified payment of approximately TRY 55,401 remains a major category uncertainty and is intentionally **not** assigned a guessed purpose. The spending total is provisional and not audited.
- Daily inferential tests are descriptive: day-to-day transactions may be serially correlated and zero-spend days can reflect use of another card. Do not infer causal effects or population differences.
