# CoStat - Requirements

> Parent: [[CoStat]]
> Tags: `#costat` `#requirements`

---

## Project Goal

Build a **domain-specific statistical analysis agent** that goes beyond chat. CoStat can:

1. Understand uploaded data
2. Ask the right research question
3. Check statistical assumptions
4. Select and run the appropriate test
5. Report effect sizes and post-hoc results
6. Explain findings at the right audience level
7. Generate publication-ready outputs

---

## Core Principles

| Principle | Description |
|---|---|
| **Statistical rigor first** | Every test is preceded by assumption checking. Results always include effect sizes. |
| **User is in control** | Assumptions are shown to the user; the user decides whether to proceed or switch methods. |
| **Transparency** | The agent always explains *why* it chose a method, not just *what* result it got. |
| **Audience-aware output** | Explanations are tailored — plain English by default, with on-demand statistician/academic/business modes. See [[CoStat - Explanation Modes]]. |
| **No p-value worship** | p-values are always paired with [[CoStat - Effect Sizes]] and confidence intervals. |

---

## In-Scope Features (v1)

### Data Ingestion & Understanding
- Upload: CSV, Excel (.xlsx), survey exports, experiment tables → [[CoStat - Data Ingestion]]
- Variable type detection (continuous, categorical, binary, ordinal, count)
- Outlier flagging, distribution summaries → [[CoStat - Exploratory Data Analysis]]
- Missing data detection and user-driven handling → [[CoStat - Missing Data]]
- Likert scale flagging (always prompt user on treatment) → [[CoStat - Likert Scale Handling]]

### Research Question Elicitation
- Interactive guided prompts → [[CoStat - Research Question Elicitation]]
- Categories: group comparison, prediction, association, before-after, time series

### Assumption Checking
- Normality, homogeneity, sphericity, independence → [[CoStat - Assumption Checking]]
- Show results, suggest alternatives, **user decides**

### Statistical Tests

**Parametric** → [[CoStat - Parametric Tests]]
- One-sample, independent, paired t-test
- One-way, two-way, repeated-measures ANOVA
- Chi-square (goodness-of-fit, independence)
- Pearson correlation

**Nonparametric** → [[CoStat - Nonparametric Tests]]
- Mann-Whitney U, Wilcoxon signed-rank
- Kruskal-Wallis, Friedman
- Spearman, Kendall's τ
- Fisher's exact test

**Regression** → [[CoStat - Regression Methods]]
- Simple & multiple linear regression
- Binary & multinomial logistic regression
- Ordinal logistic regression
- Poisson & negative binomial regression (count outcomes)

### Results Reporting
- Effect sizes — always mandatory → [[CoStat - Effect Sizes]]
- Confidence intervals alongside all estimates
- Post-hoc tests auto-run with correction explanation → [[CoStat - Post-hoc Tests]]
- A priori and post hoc power analysis → [[CoStat - Power Analysis]]
- Bayesian alternatives (optional/advanced) → [[CoStat - Bayesian Methods]]

### Output Generation → [[CoStat - Output Formats]]
- Markdown report
- PDF
- PowerPoint
- LaTeX (Methods + Results section)
- Jupyter Notebook

---

## Out of Scope (v1)

- Time series forecasting (ARIMA, Prophet)
- Structural Equation Modeling (SEM)
- Principal Component Analysis / Factor Analysis
- Cluster analysis
- Real-time database connections
- Multilevel / mixed-effects models (deferred to v2)

---

## Non-Goals

- CoStat is **not** a general-purpose chatbot
- CoStat does **not** make the statistical decision for the user when assumptions are violated — it informs and defers
- CoStat does **not** clean data automatically without user confirmation

---

## Related Notes

- [[CoStat - Architecture]] — Technical design
- [[CoStat - Test Selection Logic]] — How the agent routes to the right method
