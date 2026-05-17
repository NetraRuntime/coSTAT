# CoStat - Likert Scale Handling

> Parent: [[CoStat]]
> Triggered by: [[CoStat - Data Ingestion]]
> Feeds into: [[CoStat - Test Selection Logic]]
> Tags: `#costat` `#measurement` `#likert`

---

## The Core Debate

Likert-scale items (e.g. 1–5 or 1–7 response scales) sit at the intersection of ordinal and interval measurement. This has real consequences for which statistical tests are valid.

| Treatment | Assumption | Appropriate Tests |
|---|---|---|
| **Ordinal** | Distances between points are unequal; only rank order is meaningful | [[CoStat - Nonparametric Tests]] (Mann-Whitney, Kruskal-Wallis, Spearman) |
| **Interval** | Distances between points are equal; arithmetic mean is meaningful | [[CoStat - Parametric Tests]] (t-test, ANOVA, Pearson) |

---

## CoStat Policy: Always Flag and Ask

CoStat **never silently assumes** ordinal or interval treatment for Likert columns. When a Likert column is detected (integer values in a 1–5 or 1–7 range), the agent:

1. Flags the column(s) explicitly
2. Presents both positions to the user (arguments for each)
3. Asks the user to choose a treatment
4. Records the decision in the analysis metadata

> This decision persists throughout the session. It directly determines the test family in [[CoStat - Test Selection Logic]].

---

## Arguments Presented to User

### For Ordinal Treatment
- Respondents may not perceive equal steps between 1→2 and 4→5
- Technically, Likert items are rank-ordered categories
- Safer choice when n is small or distribution is highly skewed

### For Interval Treatment
- Widely accepted in social science and psychology research when scale has ≥5 points
- Allows more powerful parametric tests
- Normality of the *composite scale* (if multiple items are averaged) is often defensible
- Large literature supports this pragmatic approach (Norman, 2010; Sullivan & Artino, 2013)

---

## Composite Scales vs. Single Items

| Scenario | Recommendation Shown to User |
|---|---|
| Single Likert item | Lean toward ordinal; flag strongly |
| Composite scale (summed/averaged ≥5 items) | Interval treatment more defensible; CLT applies |
| Bipolar scale (e.g. -3 to +3) | Treated the same as 1–7; user decides |

---

## Related Notes

- [[CoStat - Data Ingestion]] — Where Likert detection occurs
- [[CoStat - Test Selection Logic]] — How this decision routes to parametric vs. nonparametric
- [[CoStat - Parametric Tests]] — If interval treatment chosen
- [[CoStat - Nonparametric Tests]] — If ordinal treatment chosen
