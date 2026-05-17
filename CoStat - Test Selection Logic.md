# CoStat - Test Selection Logic

> Parent: [[CoStat]]
> Depends on: [[CoStat - Research Question Elicitation]], [[CoStat - Assumption Checking]]
> Feeds into: [[CoStat - Parametric Tests]], [[CoStat - Nonparametric Tests]], [[CoStat - Regression Methods]]
> Tags: `#costat` `#routing` `#decision`

---

## Purpose

The decision engine. Takes the research question and assumption check results, and routes to the correct statistical method.

---

## Primary Decision Tree

```
What is the goal?
│
├─► COMPARE GROUPS
│       │
│       ├─► 2 groups, independent
│       │       ├─► Normal + equal var  → Independent t-test       [[CoStat - Parametric Tests]]
│       │       ├─► Normal + unequal var → Welch t-test             [[CoStat - Parametric Tests]]
│       │       └─► Non-normal / ordinal → Mann-Whitney U            [[CoStat - Nonparametric Tests]]
│       │
│       ├─► 2 groups, paired
│       │       ├─► Normal differences  → Paired t-test             [[CoStat - Parametric Tests]]
│       │       └─► Non-normal          → Wilcoxon signed-rank       [[CoStat - Nonparametric Tests]]
│       │
│       ├─► 3+ groups, independent
│       │       ├─► Normal + equal var  → One-way ANOVA             [[CoStat - Parametric Tests]]
│       │       │       └─► Significant → Post-hoc tests            [[CoStat - Post-hoc Tests]]
│       │       └─► Non-normal / ordinal → Kruskal-Wallis            [[CoStat - Nonparametric Tests]]
│       │               └─► Significant → Dunn's test               [[CoStat - Post-hoc Tests]]
│       │
│       ├─► 3+ groups, repeated measures
│       │       ├─► Sphericity met       → Repeated-measures ANOVA  [[CoStat - Parametric Tests]]
│       │       └─► Sphericity violated  → Friedman test            [[CoStat - Nonparametric Tests]]
│       │
│       └─► 2+ factors (factorial)
│               └─► Two-way ANOVA ± interaction                     [[CoStat - Parametric Tests]]
│
├─► TEST ASSOCIATION
│       │
│       ├─► Continuous × Continuous
│       │       ├─► Normal, linear       → Pearson r                [[CoStat - Parametric Tests]]
│       │       └─► Non-normal / ordinal → Spearman / Kendall's τ   [[CoStat - Nonparametric Tests]]
│       │
│       └─► Categorical × Categorical
│               ├─► Expected counts ≥ 5  → Chi-square test          [[CoStat - Parametric Tests]]
│               └─► Small counts         → Fisher's exact test      [[CoStat - Nonparametric Tests]]
│
├─► PREDICT (continuous outcome)
│       ├─► 1 predictor                  → Simple linear regression
│       └─► Multiple predictors          → Multiple linear regression [[CoStat - Regression Methods]]
│
├─► PREDICT (binary outcome)
│       └─► Binary / multinomial / ordinal → Logistic regression    [[CoStat - Regression Methods]]
│
├─► PREDICT (count outcome)
│       └─► Count data                  → Poisson / NegBin regression [[CoStat - Regression Methods]]
│
└─► ONE SAMPLE
        ├─► Normal                       → One-sample t-test        [[CoStat - Parametric Tests]]
        └─► Non-normal                   → Wilcoxon signed-rank      [[CoStat - Nonparametric Tests]]
```

---

## Assumption Failure Protocol

When [[CoStat - Assumption Checking]] returns a violation, CoStat:

1. Reports the failed assumption with the test statistic and p-value
2. Recommends the nonparametric or robust alternative
3. **Defers to the user** — presents both options with a brief note on trade-offs
4. Records the user's decision in the analysis metadata

**Example**:
> "Shapiro-Wilk test: W = 0.91, p = 0.02 → normality rejected.
> Recommended alternative: Mann-Whitney U test.
> Proceed with t-test anyway? (n = 45; t-test is robust to mild violations)"

---

## Special Routing Cases

| Situation | Action |
|---|---|
| Likert outcome | → [[CoStat - Likert Scale Handling]] before routing |
| Missing data present | → [[CoStat - Missing Data]] strategy confirmed before test |
| Small n (< 30) | Extra warning on normality; bootstrapping suggested |
| Survey data with design weights | Warning: complex survey design detected — weighted analysis needed → [[STAT 344 - Sample Surveys]] |
| Time series data | Flagged as out of scope for v1 → [[STAT 443 - Time Series and Forecasting]] |

---

## Related Notes

- [[CoStat - Assumption Checking]] — gates the parametric route
- [[CoStat - Parametric Tests]] — destination for parametric path
- [[CoStat - Nonparametric Tests]] — destination for nonparametric path
- [[CoStat - Regression Methods]] — destination for prediction path
- [[STAT 200 - Elementary Statistics for Applications]] — classical test framework
- [[STAT 305 - Introduction to Statistical Inference]] — Neyman-Pearson decision theory
