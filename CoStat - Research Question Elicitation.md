# CoStat - Research Question Elicitation

> Parent: [[CoStat]]
> Depends on: [[CoStat - Exploratory Data Analysis]]
> Feeds into: [[CoStat - Test Selection Logic]]
> Tags: `#costat` `#ux` `#workflow`

---

## Purpose

Before selecting a statistical test, CoStat must understand what the user is trying to answer. This step translates a vague analytical goal into a well-defined **statistical question**, which then routes to the correct method.

---

## Guided Questions

CoStat presents the following questions in sequence, narrowing the research question:

### Step 1: What is the primary goal?

| Option | Description | Leads to |
|---|---|---|
| **Compare groups** | Are two or more groups different on some outcome? | t-test, ANOVA, Mann-Whitney, Kruskal-Wallis |
| **Predict something** | Predict a numerical or categorical outcome from predictors | Regression, logistic regression |
| **Test association** | Is there a relationship between two variables? | Correlation, chi-square, regression |
| **Before vs. after** | Measure change in the same subjects over time | Paired t-test, Wilcoxon signed-rank, repeated-measures ANOVA |
| **Time series** | Data ordered over time; interest in trends or forecasts | Flagged: time series out of scope for v1 → [[STAT 443 - Time Series and Forecasting]] |

### Step 2: What type is the outcome variable?

| Outcome Type | Detected From | Leads to |
|---|---|---|
| Continuous | Numeric, high cardinality | Parametric or nonparametric tests |
| Binary (0/1) | Exactly 2 values | Logistic regression, chi-square, proportions test |
| Categorical (>2 categories) | Nominal with few levels | Chi-square, multinomial logistic |
| Ordinal / Likert | → [[CoStat - Likert Scale Handling]] | Nonparametric or (conditionally) parametric |
| Count | Non-negative integers | Poisson/negative binomial regression |

### Step 3: How many groups or predictors?

- **1 group** → one-sample tests
- **2 groups** → two-sample tests; paired vs. independent?
- **3+ groups** → ANOVA or Kruskal-Wallis
- **1 continuous predictor** → correlation / simple regression
- **Multiple predictors** → multiple regression

### Step 4: Is the data paired or independent?

| Structure | Example | Test Family |
|---|---|---|
| **Independent** | Two different groups of people | Independent t-test, Mann-Whitney |
| **Paired/Matched** | Same person before and after; twins | Paired t-test, Wilcoxon signed-rank |
| **Repeated measures** | Same person at 3+ time points | Repeated-measures ANOVA, Friedman |

---

## Output of This Step

After elicitation, CoStat produces a **question summary card**:

```
Research Question Summary
─────────────────────────────────────────
Goal:          Compare groups
Outcome:       Continuous (score)
Groups:        3 (Group A, B, C)
Structure:     Independent samples
───────────────────────────────────────── 
→ Candidate tests: One-way ANOVA / Kruskal-Wallis
→ Next step: Assumption checking
```

---

## Special Cases

| Situation | Action |
|---|---|
| User unsure of goal | CoStat shows sample analysis outputs and asks "Which looks like your question?" |
| Multiple outcomes | Prompt: prioritize one primary outcome for the main analysis; secondary as exploratory |
| Outcome not in dataset | Prompt: "Which column is the main outcome you want to study?" |
| Group variable detected ambiguously | CoStat presents top 3 candidate columns with value distributions |

---

## Related Notes

- [[CoStat - Exploratory Data Analysis]] — context from EDA shapes question framing
- [[CoStat - Test Selection Logic]] — receives the question output and routes to method
- [[CoStat - Likert Scale Handling]] — intercepts when ordinal data is the outcome
- [[DSCI 100 - Introduction to Data Science]] — types of statistical questions (predictive, inferential, descriptive)
