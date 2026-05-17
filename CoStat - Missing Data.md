# CoStat - Missing Data

> Parent: [[CoStat]]
> Triggered by: [[CoStat - Exploratory Data Analysis]]
> Tags: `#costat` `#data-quality`

---

## Purpose

Missing data is detected, characterized, and reported. CoStat **does not impute or remove data automatically** — the user selects a strategy after seeing the missingness profile.

---

## Detection

For each column, CoStat reports:

| Metric | Description |
|---|---|
| N missing | Raw count of NAs |
| % missing | Proportion of total rows |
| Pattern | MCAR, MAR, MNAR assessment (see below) |
| Location | Which rows? Random or systematic? |

A **missingness heatmap** is generated to visualize patterns across columns.

---

## Missingness Mechanism

CoStat explains the probable mechanism to the user:

| Mechanism | Description | Implication |
|---|---|---|
| **MCAR** — Missing Completely At Random | No relationship between missingness and any variable | Listwise deletion is valid; minimal bias |
| **MAR** — Missing At Random | Missingness depends on *observed* variables, not the missing value itself | Multiple imputation preferred |
| **MNAR** — Missing Not At Random | Missingness depends on the *unobserved* (missing) value itself | Serious bias risk; model or sensitivity analysis needed |

> CoStat does not formally test MCAR/MNAR — it flags patterns and explains implications, then defers to the user.

---

## User-Selectable Strategies

The agent presents the options below and asks the user to choose:

| Strategy | Description | When Appropriate |
|---|---|---|
| **Listwise deletion** (complete case) | Remove rows with any missing value in analysis columns | MCAR; low % missing (<5%) |
| **Mean/Median imputation** | Replace NAs with column mean (continuous) or mode (categorical) | Quick; acceptable if % missing is small and MCAR |
| **Multiple Imputation (MICE)** | Impute `m` datasets, run analysis on each, pool results | MAR; higher % missing; rigorous approach |
| **Flag and exclude per analysis** | Treat missingness as a variable; include missingness indicator | MNAR exploration |

> Imputation is performed on the **analysis subset only**, not on the full dataset wholesale.

---

## Thresholds & Warnings

| Condition | Agent Behavior |
|---|---|
| Any column > 20% missing | Warning: high missingness — strongly recommend MICE or exclusion |
| Key outcome variable has any missing | Warning: outcome missingness can introduce bias |
| All rows complete | Confirmation: no missing data detected — no action needed |

---

## Related Notes

- [[CoStat - Exploratory Data Analysis]] — Detects and surfaces missing values
- [[CoStat - Assumption Checking]] — Imputed data may affect normality; noted in assumption report
- [[CoStat - Output Formats]] — Missing data summary included in reports
