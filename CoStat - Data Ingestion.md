# CoStat - Data Ingestion

> Parent: [[CoStat]]
> Part of: [[CoStat - Requirements]]
> Next step: [[CoStat - Exploratory Data Analysis]]
> Tags: `#costat` `#data`

---

## Purpose

The entry point of CoStat. The agent receives a dataset, parses it, identifies structure, and prepares a metadata profile before any analysis begins.

---

## Supported Input Formats

| Format | Notes |
|---|---|
| CSV | Standard delimiter-separated values |
| Excel `.xlsx` / `.xls` | Multi-sheet support; user selects active sheet |
| Survey exports | Qualtrics, Google Forms, SurveyMonkey CSV exports |
| Experiment tables | Wide and long format both handled |
| Database table dump | SQL-exported CSVs or direct paste |

---

## Column Detection

For each column, the agent detects:

| Property | Method |
|---|---|
| **Column name** | Raw header string |
| **Data type** | `int`, `float`, `string`, `boolean`, `date` |
| **Statistical variable type** | See below |
| **Unique value count** | Cardinality check |
| **Missing value count** | → [[CoStat - Missing Data]] |
| **Sample values** | First 5 non-null values shown to user |

---

## Variable Type Detection

The agent infers statistical variable type from column characteristics:

| Inferred Type | Detection Rule |
|---|---|
| **Continuous** | Numeric, high cardinality (>20 unique values) |
| **Categorical (nominal)** | String or low-cardinality numeric (≤10 unique values) |
| **Binary** | Exactly 2 unique values |
| **Ordinal** | Detected via column name keywords (e.g. "rank", "level", "scale") OR Likert-range numeric |
| **Count** | Non-negative integers, likely Poisson-distributed outcome |
| **Date/Time** | Parsed datetime columns — flagged for potential time series |

> **Likert detection**: Any numeric column with integer values in range 1–5 or 1–7 is flagged for the Likert handling step → [[CoStat - Likert Scale Handling]]

---

## User Confirmation Step

After detection, the agent presents a **variable type summary table** and asks the user to:

1. Confirm or correct each column's inferred type
2. Designate roles: **outcome (dependent)**, **predictor (independent)**, **grouping**, **covariate**, or **ignore**
3. Confirm the unit of observation (row = person, row = trial, row = time point, etc.)

---

## Data Shape Handling

| Shape | Handling |
|---|---|
| **Wide format** | Common in repeated-measures; agent offers to reshape to long format |
| **Long format** | Standard; direct use |
| **Single-group** | Triggers one-sample test options |
| **Multiple groups** | Triggers group-comparison path |

---

## Related Notes

- [[CoStat - Exploratory Data Analysis]] — What happens after ingestion
- [[CoStat - Missing Data]] — Missing value handling strategy
- [[CoStat - Likert Scale Handling]] — Ordinal vs. interval decision
- [[CoStat - Research Question Elicitation]] — Downstream question framing
