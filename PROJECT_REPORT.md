# Project report — The Cost of Erasmus

*DSA 210 | A personal-data exploration of recorded spending during an Erasmus exchange in Poland*

## Abstract

This study explores spending patterns from **my own Akbank transaction history** during an Erasmus academic term (18 February–28 June 2026). From 835 dated transactions within the 131-day interval, 388 outgoing records were provisionally classified as consumer expenses. Their account-recorded total was **TRY 265,886.94** (excluding TRY 500.47 in separately identified banking/FX charges). Spending is measured as nominal Turkish lira, often converted by the bank from foreign-currency card purchases, so it is not an inflation-adjusted cost-of-living estimate. Initial merchant classification left 53.29% of expense value unclear. A conservative second pass on the owner's descriptions inferred broad categories for 70 records, reducing the unresolved share to **32.28%**. Means were TRY 2,297.23 per weekday and TRY 1,374.87 per weekend day, including days with no recorded purchases. A two-sided permutation test did not find a statistically significant difference (p=0.4134). A scenario that assigns half of my restaurant bills over TRY 1,000 to a travelling companion reattributes TRY 9,955.94 of recorded spending but **does not alter money paid or establish actual debt repayment**.

## 1. Research questions

1. How did my recorded nominal spending change across my Erasmus term?
2. Did calendar-day recorded spending differ between weekdays and weekends?
3. How much do merchant-label uncertainty and an informal meal-sharing rule alter the interpretation of category spending?

## 2. Data and provenance

**Permitted source:** my own personal Akbank transaction history. Original export covered 15 February–15 July 2026; analysis is restricted to the academic Erasmus interval, 18 February–28 June inclusive. This is an observational, single-person dataset; it is not a representative sample of Erasmus students. Only aggregate summaries are publicly available; the original statements and detailed cleaned records stay private. A companion's bank records are **not included** in the course dataset.

The recorded Turkish-lira amount is the bank-statement amount, not the underlying original-currency price; changing FX rates affect cross-month comparisons. Transfers, incoming deposits, cash withdrawals, and separate FX fees are excluded under documented classification rules. A transaction labelled *Include* still represents a provisional consumer expense, not a verified receipt. An expense may have been paid for other people.

## 3. Reproducible processing

1. Extract date, signed account amount, tentative category, transaction type and inclusion flag from the owner's export. Remove names, payment narratives, IBANs, balances, exact times and identifying third-party details from the private working CSV.
2. Filter to the fixed 131-day academic term. Count only negative **Include** rows, excluding separately recorded fee and FX-tax entries.
3. Reclassify **70 previously uncertain entries** using recognizable merchant names *inside the private environment*. Such category assignments are **inferred**, not individually verified. Ambiguous descriptions remain in an unknown category.
4. Aggregate expenses by calendar day, month and category. Zero-transaction days are included in daily means.
5. Test the difference in mean calendar-day spending using 10,000 random permutations, and compute a nonparametric bootstrap confidence interval with 10,000 resamples (fixed random seed). These tests are exploratory and do not control for serial dependence.
6. Apply the declared hypothetical meal-sharing threshold strictly to the owner's restaurant/café purchases, and vary the threshold to assess sensitivity.

See `METHODS.md`, `analysis.py`, `erasmus_spending_analysis.ipynb` and `results_summary.json`.

## 4. Findings

### 4.1 Monthly pattern

![Monthly nominal spending](figures/01_monthly_spending.svg)

The greatest recorded monthly spend is in **June (TRY 88,764.59)**. Both February and June are **partial months** in this study; the chart should not be interpreted as a full-month like-for-like comparison. This is spending recorded on one bank account, which can vary due to timing of purchases and exchange rates.

### 4.2 Weekday versus weekend

![Calendar-day average](figures/02_weekday_weekend_boxplot.svg)

| Statistic | Recorded value |
|---|---:|
| Academic-term calendar days | 131 |
| Weekdays / weekend days | 93 / 38 |
| Mean weekday spending | TRY 2,297.23 |
| Mean weekend spending | TRY 1,374.87 |
| Weekend − weekday mean | TRY −922.36 |
| Two-sided permutation test | p = 0.4134 |
| Bootstrap 95% interval for difference | [TRY −2,439.82, TRY 172.46] |

At 5% significance, **we do not reject** the no-difference null hypothesis. This does not prove equality. The bootstrap interval spans zero. The single-person time series, calendar structure and large purchases all limit the interpretation of these exploratory p-values.

**Outlier sensitivity:** The five largest individual outgoing transactions represent about **31.3%** of the provisional spending total. Excluding the single largest transaction changes mean weekday spending to approximately **TRY 1,701.52**, leaving the weekend mean at **TRY 1,374.87**; the two-sided permutation test remains nonsignificant (approximately p=0.3633). This is a stress test, **not** a claim that the removed purchase was invalid.

### 4.3 Category uncertainty

![Provisional categories](figures/03_category_totals.svg)

The initial unknown-category share was 53.29%. After merchant-name inference it is **32.28%**. Restaurants/cafés and transport increased because recognisable previously unknown payments could be assigned to plausible categories. These changes arise from **classification**, not from newly invented spending. A high-value ambiguous transaction is intentionally left unclassified. Therefore, category totals remain provisional and should not be interpreted as verified consumption shares.

### 4.4 Scenario: paying for shared meals

![Recorded and scenario-attributed meals](figures/05_meal_allocation_scenario.svg)

During travel, a companion often booked lodging while I paid for shared daily expenses. My data alone cannot verify which of those payments settled a lodging balance, because the counterpart's records are excluded from the course dataset.

A **user-reported scenario**, rather than a measured debt ledger, assigns half of **my own** restaurant/café purchases strictly greater than TRY 1,000 to my companion's consumption. With the improved category classification, **nine** transactions qualify, with recorded gross value **TRY 19,911.83**. Their imputed companion half totals **TRY 9,955.94**. The remaining owner portion of the qualifying bills is TRY 9,955.89 due to transaction-level cent rounding. The recorded cash outflow remains unchanged and accommodation is **not** artificially increased by this value.

![Threshold sensitivity](figures/06_threshold_sensitivity.svg)

| Restaurant-bill threshold, exclusive | Imputed companion portion |
|---:|---:|
| TRY 0 | TRY 26,852.21 |
| TRY 500 | TRY 22,811.38 |
| **TRY 1,000** | **TRY 9,955.94** |
| TRY 1,500 | TRY 7,544.21 |
| TRY 2,000 | TRY 6,578.42 |

The substantial sensitivity demonstrates why this cannot be marketed as a true reconciliation of who owed whom money. Earlier 3-transaction / TRY 4,069.65 estimates were superseded by the merchant-category audit, not added to the revised total.

## 5. Limitations and interpretation

- The statement reports **TRY converted by the bank**, whereas real travel expenses occurred in several currencies. Nominal month comparisons combine purchase behavior and FX movements.
- Not all consumption is in the account: cash, other cards, and expenses booked by another person may be missing.
- The largest unknown transaction and **32.28%** unresolved category value limit firm category conclusions.
- Merchant naming is not always enough to identify the underlying purchase; restaurant payments may cover more than one person.
- The half-split/TRY 1,000 rule is **assumed**, not independently verified; shared lodging from someone else's records is omitted by design.
- The permutation test ignores potential dependence across adjacent days; findings are descriptive, not causal or generalizable.
- Public artifacts preserve only **aggregate** statistics to protect private and third-party finances.

## 6. Conclusion

This analysis shows both the possibilities and limitations of applying data science to ordinary personal finance records: aggregation reveals meaningful temporal patterns, but data provenance, incomplete merchant classification, shared payments and exchange-rate conversion can materially alter their interpretation. **No statistically significant weekday/weekend difference was detected.** The most defensible result is the transparent comparison of bank-recorded expense patterns with a clearly labelled shared-meal scenario—and the measurable uncertainty remaining in that scenario.

## 7. Deliverables

- [README overview](README.md)
- [Code and methodological decisions](analysis.py)
- [Jupyter notebook (runs on public aggregates)](erasmus_spending_analysis.ipynb)
- [Methods and limitations](METHODS.md)
- [Machine-readable, aggregated results](results_summary.json)

**Privacy:** No original Akbank export, companion statements, detailed transaction histories or account identifiers are included in this public repository.
