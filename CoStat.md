# CoStat

> **Version**: v1 (in design)  
> **Stack**: Python 3.11+ · `scipy` · `statsmodels` · `pingouin` · `rich` CLI · LLM for language only  
> Tags: `#costat` `#project` `#statistics` `#agent`

---

## What CoStat Is

CoStat is a **domain-specific statistical analysis agent**. It is not a general-purpose chatbot.

Given a dataset and a research question, CoStat:
1. Inspects and summarises the data (EDA)
2. Handles missing values with a user-chosen strategy
3. Asks the right questions to frame the research goal precisely
4. Checks all statistical assumptions before selecting a test
5. Runs the correct test — parametric, nonparametric, or regression
6. Reports effect sizes and confidence intervals (always — never optional)
7. Runs post-hoc comparisons automatically when needed
8. Computes power (retrospective) and, on request, a priori sample size
9. Explains the result in plain English, statistician, business, or APA language
10. Exports a publication-ready report in the format the user needs

Every statistical decision is made by **deterministic Python code**. The LLM is used only to drive the research question dialogue and to render the final written explanation. It never selects the test, never checks assumptions, and never computes a number.

---

## The Problem It Solves

Most researchers who need statistics are not statisticians. They either:
- Run the wrong test (ignore assumptions, skip effect sizes, misread p-values), or
- Use a statistician as a black box (no understanding of what was done or why)

CoStat closes that gap. It enforces rigour at every step, explains every decision, and keeps the user in control of all judgment calls — without requiring them to know the methodology upfront.

---

## Core Non-Negotiables

These rules are hardcoded — they cannot be turned off by configuration.

| Rule | Why |
|---|---|
| Assumption checks always run before test selection | Selecting a test without checking assumptions is methodologically unsound |
| Effect sizes always appear in output | p-values alone are insufficient; effect size is the scientific result |
| User decides on assumption violations, not the agent | The agent recommends; the researcher chooses |
| Post-hoc tests auto-run after any significant omnibus test | Reporting only F(overall) without pairwise comparisons is incomplete |
| Every number traces back to a logged deterministic function call | Reproducibility is not optional |

---

## What CoStat Is NOT

- Not a general chatbot — it will not answer "what is a p-value" in isolation
- Not a machine learning platform — no clustering, PCA, gradient boosting (v1)
- Not a time series tool — ARIMA/Prophet out of scope for v1
- Not a SEM or multilevel modelling tool — deferred to v2
- Not a data cleaning tool — it handles missing data but not schema repair or outlier deletion without user consent

---

## Full Pipeline

Each step links to the note that defines its behaviour in full.

```
┌─────────────────────────────────────────────────────────────┐
│  costat analyze data.csv                                    │
└──────────────────────┬──────────────────────────────────────┘
                       │
          ┌────────────▼─────────────┐
          │  1. Data Ingestion       │  → [[CoStat - Data Ingestion]]
          │     CSV / Excel / SPSS   │
          └────────────┬─────────────┘
                       │
          ┌────────────▼─────────────┐
          │  2. EDA                  │  → [[CoStat - Exploratory Data Analysis]]
          │     Distributions,       │
          │     outliers, summaries  │
          └────────┬────────┬────────┘
                   │        │
       ┌───────────▼─┐  ┌───▼──────────────────┐
       │ 3. Missing  │  │ 4. Likert Flag        │
       │    Data     │  │    (if applicable)    │
       │  ← gate 1 → │  │  → [[CoStat - Likert Scale Handling]]
       └───────────┬─┘  └───────────────────────┘
                   │  → [[CoStat - Missing Data]]
                   │
          ┌────────▼─────────────────┐
          │  5. Research Question    │  → [[CoStat - Research Question Elicitation]]
          │     LLM dialogue         │
          │     ← gate 2 →           │
          └────────┬─────────────────┘
                   │
          ┌────────▼─────────────────┐
          │  6. Assumption Checks    │  → [[CoStat - Assumption Checking]]
          │     Shapiro-Wilk,        │
          │     Levene, Mauchly      │
          └────────┬─────────────────┘
                   │
          ┌────────▼─────────────────┐
          │  7. Test Selection       │  → [[CoStat - Test Selection Logic]]
          │     Rule-based, not LLM  │
          │     ← gate 3 if FAIL →   │
          └────────┬─────────────────┘
                   │
          ┌────────┴──────┬──────────────┐
          │               │              │
  ┌───────▼──────┐ ┌──────▼──────┐ ┌────▼────────────┐
  │ Parametric   │ │Nonparametric│ │  Regression     │
  │ t / ANOVA /  │ │Mann-Whitney │ │  OLS / Logistic │
  │ chi-square   │ │Kruskal etc. │ │  Poisson / NB   │
  └───────┬──────┘ └──────┬──────┘ └────┬────────────┘
          └───────────────┴─────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  8. Effect Sizes             │  → [[CoStat - Effect Sizes]]
          │     Cohen's d / η² / OR / R² │
          └───────────────┬──────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  9. Post-hoc (if needed)     │  → [[CoStat - Post-hoc Tests]]
          │     Tukey / Dunn+Holm        │
          └───────────────┬──────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  10. Power Analysis          │  → [[CoStat - Power Analysis]]
          │      Post hoc + a priori     │
          └───────────────┬──────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  11. Bayesian (optional)     │  → [[CoStat - Bayesian Methods]]
          └───────────────┬──────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  12. Explanation             │  → [[CoStat - Explanation Modes]]
          │      LLM call                │
          │      ← gate 4: pick mode →   │
          └───────────────┬──────────────┘
                          │
          ┌───────────────▼──────────────┐
          │  13. Export                  │  → [[CoStat - Output Formats]]
          │      MD / PDF / LaTeX /      │
          │      PPTX / Jupyter          │
          │      ← gate 5: pick format → │
          └──────────────────────────────┘
```

**Gates** (5 points where the agent pauses and the user decides):
1. Missing data strategy
2. Research question confirmation
3. Assumption violation override
4. Explanation mode selection
5. Export format selection

---

## Technology Stack

| Layer | Tools |
|---|---|
| Runtime | Python 3.11+ |
| Data | `pandas`, `numpy`, `openpyxl`, `pyreadstat` |
| Statistics | `scipy.stats`, `statsmodels`, `pingouin`, `scikit-posthocs` |
| Bayesian | `pymc`, `bambi` |
| Visualisation | `matplotlib`, `seaborn` (Okabe-Ito palette) |
| Output | `pandoc`, `python-pptx`, `nbformat`, `jinja2` |
| CLI | `rich` (live updates, panels, tables, spinners) |
| LLM | OpenAI / Anthropic — orchestration + language only |
| Logging | JSONL session, API, and analysis logs per run |

Full technical design → [[CoStat - Architecture]]  
CLI interaction design → [[CoStat - Interface]]

---

## Note Index

### Project Design
- [[CoStat - Requirements]] — Goals, scope, and non-goals
- [[CoStat - Architecture]] — Tech stack, state machine, agentic loop, logging schema
- [[CoStat - Interface]] — CLI design, live updates, confirmation gates, CLI flags

### Data Layer
- [[CoStat - Data Ingestion]] — Supported formats, column detection, variable typing
- [[CoStat - Exploratory Data Analysis]] — Distributions, outliers, summaries
- [[CoStat - Missing Data]] — Detection, reporting, user-chosen strategies
- [[CoStat - Likert Scale Handling]] — Ordinal vs. interval debate; always flagged

### Analysis Engine
- [[CoStat - Research Question Elicitation]] — Guided question framing → question card
- [[CoStat - Test Selection Logic]] — Full decision tree: goal → groups → paired → parametric/nonparametric
- [[CoStat - Assumption Checking]] — Shapiro-Wilk, Levene, Mauchly, regression diagnostics
- [[CoStat - Parametric Tests]] — t-tests, ANOVA, chi-square, Pearson r
- [[CoStat - Nonparametric Tests]] — Mann-Whitney, Kruskal-Wallis, Spearman, Friedman, etc.
- [[CoStat - Regression Methods]] — OLS, logistic (binary/multinomial/ordinal), Poisson, NegBin

### Results Layer
- [[CoStat - Effect Sizes]] — Cohen's d, η², Cramér's V, OR, R² — always reported
- [[CoStat - Post-hoc Tests]] — Tukey HSD (default), Bonferroni, Holm, Dunn; auto-run
- [[CoStat - Power Analysis]] — Post hoc power + a priori sample size
- [[CoStat - Bayesian Methods]] — Bayes factors, credible intervals (optional/advanced)

### Output Layer
- [[CoStat - Explanation Modes]] — Plain English (default), Statistician, Business, Academic/APA
- [[CoStat - Output Formats]] — Markdown, PDF, LaTeX, PowerPoint, Jupyter Notebook
