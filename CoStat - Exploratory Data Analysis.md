# CoStat - Exploratory Data Analysis

> Parent: [[CoStat]]
> Depends on: [[CoStat - Data Ingestion]]
> Feeds into: [[CoStat - Research Question Elicitation]], [[CoStat - Assumption Checking]]
> Tags: `#costat` `#eda`

---

## Purpose

Before any hypothesis testing, CoStat performs a structured EDA to understand the data's shape, quality, and key characteristics. EDA output also informs which statistical tests are viable.

---

## EDA Pipeline

```
Column Profiles
    └─► Distribution Summaries
    └─► Missing Value Report  ──► [[CoStat - Missing Data]]
    └─► Outlier Detection
    └─► Pairwise Relationships (optional)
    └─► EDA Report Summary
```

---

## 1. Univariate Summaries

### Continuous Variables

| Statistic | Description |
|---|---|
| N, N missing | Count and missingness |
| Mean, Median, Mode | Central tendency |
| Std Dev, Variance | Spread |
| Min, Max, Range | Extremes |
| Q1, Q3, IQR | Quartiles and interquartile range |
| Skewness | Departure from symmetry |
| Kurtosis | Tail heaviness |
| 95% CI of the mean | Via t-distribution |

Visualizations: histogram, box plot, Q-Q plot

### Categorical Variables

| Statistic | Description |
|---|---|
| Frequency table | Count and % per category |
| Mode | Most frequent value |
| N unique | Cardinality |

Visualizations: bar chart, pie chart (for ≤6 categories)

---

## 2. Outlier Detection

CoStat uses **two complementary methods** and flags, does not auto-remove:

| Method | Rule | When Used |
|---|---|---|
| **IQR method** | Values < Q1 − 1.5×IQR or > Q3 + 1.5×IQR | Default for skewed data |
| **Z-score method** | \|z\| > 3 | For roughly normal distributions |
| **Grubbs' test** | Formal test for single outlier | On user request |

> Outliers are **flagged and shown** to the user. The agent does not remove them automatically. Outlier decisions feed into [[CoStat - Assumption Checking]] (normality sensitivity).

---

## 3. Distribution Shape

Each continuous variable is evaluated for:

- **Skewness**: |skewness| > 1 → flagged as substantially skewed
- **Kurtosis**: Excess kurtosis > 3 → flagged as heavy-tailed
- **Normality**: See [[CoStat - Assumption Checking]] for formal tests (Shapiro-Wilk, K-S)

The Q-Q plot is always generated for continuous outcome variables.

---

## 4. Bivariate Summaries (Optional Pre-Analysis)

If the user has designated a dependent variable, CoStat optionally generates:

| Relationship | Summary |
|---|---|
| Continuous × Continuous | Scatterplot + Pearson/Spearman r preview |
| Continuous × Categorical | Side-by-side box plots, group means table |
| Categorical × Categorical | Cross-tabulation / contingency table |
| Continuous × Time | Line plot (time series preview) |

---

## 5. EDA Report

The EDA step produces a structured summary that is carried forward into:

- [[CoStat - Missing Data]] — if missing values exist
- [[CoStat - Likert Scale Handling]] — if Likert columns were detected
- [[CoStat - Research Question Elicitation]] — EDA context informs question framing
- [[CoStat - Assumption Checking]] — distribution shape informs normality checks

---

## Related Notes

- [[CoStat - Data Ingestion]] — Source of variable metadata
- [[CoStat - Missing Data]] — Handling strategy for NAs
- [[CoStat - Assumption Checking]] — Formal normality and variance tests
