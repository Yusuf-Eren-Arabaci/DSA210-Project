# The Cost of Erasmus: Personal Spending Analysis

### DSA 210 • Personal Data Science Project

How did my recorded spending change during an Erasmus exchange semester in Poland? This project analyzes an anonymized version of my **own** Akbank account transactions and compares monthly spending, day-of-week patterns, and spending categories.

**Study window:** 18 February–28 June 2026 (academic Erasmus dates). The original export covers 15 February–15 July 2026, but the core analysis restricts the period to the academic window.

**[Read the full final project report](PROJECT_REPORT.md)** — research questions, data and methods, hypotheses, exploratory statistical tests, outlier robustness, visual findings, shared-meal sensitivity, limitations and conclusion.

## Key findings

- **388** provisional expense transactions were included out of **835** academic-window records. **344** separate FX/bank-fee entries were excluded from the core purchase amount.
- Provisional Akbank-recorded expenses total **TRY 265,886.94**, excluding **TRY 500.47** in separately identified bank fees/FX taxes.
- Mean recorded daily spending was **TRY 2,297.23** on weekdays vs **TRY 1,374.87** on weekends (zero-spend days included).
- The two-sided permutation test found **p = 0.4134**. At the conventional 0.05 threshold, this does **not** provide evidence of a weekday/weekend difference. The bootstrap 95% interval for (weekend − weekday) was **TRY -2,439.82 to 172.46**.
- After a second pass using 70 merchant-name rules (inferences, not transaction-by-transaction confirmations), the ambiguous share fell from **53.29% to 32.28%**. Some large purchases remain unverified, so category attribution still has material uncertainty. Category-specific results are therefore exploratory rather than definitive.

## Shared-payment attribution: user-specified sensitivity analysis

A documented follow-up rule was added: **only my own Akbank restaurant/café purchases strictly over TRY 1,000** are treated as two-person meals, allocating 50% to my consumption and 50% to a **hypothetical contribution to joint costs**. This is not an observed reimbursement and does not alter cash outflow. The restaurant-only rule does *not* apply to my friend’s payments or unspecified grocery/merchant purchases. Following improved merchant identification, this scenario contains **9 eligible own-card bills** (TRY 19,911.83 total), assigning **TRY 9,955.94** to the hypothetical companion share. Earlier 3-bill / TRY 4,069.65 results are superseded, not additive. The threshold is subjective, so alternative cutoffs (TRY 0, 500, 1,000, 1,500, and 2,000) are shown as a sensitivity analysis.

An accompanying person's accommodation statements were examined privately for context, but they are **not included in this public course dataset**, because the course requires the student's own data. The student's own dorm payment remains separately categorized if verifiable. A complete bilateral balance sheet is **not identified** from these transaction records; no exact owed/repaid claim is made. Foreign card amounts are not simply added to TRY.

![Meal expense attribution scenario](figures/05_meal_allocation_scenario.svg)

![Threshold sensitivity](figures/06_threshold_sensitivity.svg)

## Visual overview

![Spending by month](figures/01_monthly_spending.svg)

![Weekday/weekend mean recorded spending](figures/02_weekday_weekend_boxplot.svg)

![Category totals](figures/03_category_totals.svg)

The daily spending time-series plot is generated locally by `analysis.py` using private dates, and is not published to avoid revealing individual spending patterns.

## Methods and reproducibility

1. Export owner-controlled Akbank transaction history for the Erasmus interval.
2. Remove names, IBANs, merchant descriptions, account/card numbers and transaction times. Keep a random transaction ID, date, signed TRY amount, broad category and inclusion status **locally only**.
3. Filter to academic Erasmus dates, only `Include` negative outflows, then exclude bank fees from spending; transfers, incomes, cash withdrawals and currency conversions are excluded according to preliminary transaction labels.
4. Aggregate totals by calendar date, month and broad category. Include zero-spend calendar days for weekday/weekend comparisons.
5. Run a 10,000-iteration two-sided permutation test on difference in mean daily spending; report an exploratory 10,000-replicate bootstrap 95% confidence interval, plus a Mann–Whitney comparison in the machine-readable summary.
6. Compute a declared 50/50 restaurant bill scenario and threshold sensitivity analysis; do **not** treat it as proof of repayment. Save aggregate charts and `results_summary.json`.

Run locally (Python 3.10+):

```bash
pip install -r requirements.txt
# Place the non-public CSV at private_data/transactions_private.csv
python analysis.py
```

Open [`erasmus_spending_analysis.ipynb`](erasmus_spending_analysis.ipynb) for the research narrative and reproducible walkthrough. Example input fields: `transaction_id,date,amount_try,category,transaction_type,analysis_status,confidence,academic_erasmus_period`.

## Important limitations

This is **one person's Akbank-recorded payments**, not a complete reconstruction of Erasmus spending or a benchmark for other students. TL amounts are card/bank converted at transaction time; currency conversion fluctuations mean they are not directly comparable real PLN costs. February and June are partial months. Categories are automatically inferred from own bank descriptions with partial user confirmation and a second merchant-rule pass; **32.28% of amount remains unclearly categorized** and some provisional expenses may be misclassified. This dataset is not comprehensive: the missing spending of an accompanying person is deliberately not merged into the course personal dataset. Private bank records are deliberately absent from the public repository.

## Data quality improvements

A second private review used recognisable merchant names from the owner's bank export to infer broad categories for **70 previously uncertain transactions**. This is an explicitly **inferred** categorization (e.g., recognizable restaurants, grocery chains, public transportation, digital subscriptions), not proof of what was purchased; ambiguous merchants remain unclassified. Unknown and mixed-purpose transactions were not forced into a confident label. The study retains uncertainty rather than manufacturing a balanced personal budget.

## Privacy

**Never commit `private_data/`, original Excel/PDF statements or row-level data.** The `.gitignore` excludes them. This public repository only contains code, high-level aggregate summaries and charts.
## Publication notes

The public charts are constructed from aggregate summary statistics only. Detailed time-series charts are generated locally from private data, not uploaded. The static weekday/weekend comparison displays reported group means rather than individual daily values. The public analysis script recreates the full private-data figures when the owner provides the non-public CSV.
