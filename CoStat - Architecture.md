# CoStat - Architecture

> Parent: [[CoStat]]
> See also: [[CoStat - Requirements]], [[CoStat - Test Selection Logic]]
> Tags: `#costat` `#architecture` `#technical`

---

## System Overview

```
User Input
    │
    ▼
┌──────────────────────────────────────────┐
│            CoStat Agent Layer            │
│  (LLM-assisted orchestration + routing)  │
└──────────────┬───────────────────────────┘
               │
       ┌───────▼────────┐
       │  State Machine │   ← tracks current step
       └───────┬────────┘
               │
    ┌──────────▼──────────────────────────────────┐
    │              Pipeline Steps                  │
    │                                              │
    │  1. Data Ingestion     → pandas              │
    │  2. EDA                → scipy, seaborn      │
    │  3. Missing Data       → sklearn, fancyimpute│
    │  4. Question Elicit    → LLM prompts         │
    │  5. Assumption Checks  → pingouin, scipy     │
    │  6. Test Selection     → rule-based logic    │
    │  7. Run Tests          → pingouin, scipy     │
    │  8. Effect Sizes       → pingouin            │
    │  9. Post-hoc           → pingouin, scikit-   │
    │                           posthocs           │
    │  10. Power Analysis    → pingouin, statsmodels│
    │  11. Bayesian (opt.)   → PyMC, pymc-bambi    │
    │  12. Explain           → LLM + mode template │
    │  13. Output            → pandoc / pptx / ipynb│
    └─────────────────────────────────────────────┘
```

---

## Core Technology Stack

### Language
- **Python 3.11+** — primary runtime
- **R** (optional) — accessed via `rpy2` for BayesFactor, lavaan (SEM), complex survey (`survey` package)

### Data Layer

| Library | Role |
|---|---|
| `pandas` | Data loading, wrangling, type inference |
| `numpy` | Numerical operations |
| `openpyxl` / `xlrd` | Excel file reading |
| `pyreadstat` | SPSS `.sav` / Stata `.dta` / SAS files |
| `sqlalchemy` | Optional: DB dump ingestion |

### Statistical Analysis

| Library | Role |
|---|---|
| `scipy.stats` | Core distributions, normality tests, basic tests |
| `statsmodels` | OLS, GLM, ANOVA, Durbin-Watson, ACF, Breusch-Pagan |
| `pingouin` | Effect sizes (Cohen's d, η², ω²), post-hoc, power, Bayesian t-test |
| `scikit-posthocs` | Dunn's test, Nemenyi, pairwise post-hocs |
| `lifelines` | Survival analysis (future scope) |

### Machine Learning / Regression (Advanced)

| Library | Role |
|---|---|
| `scikit-learn` | Ridge/LASSO, cross-validation, ROC, confusion matrix |
| `statsmodels.formula.api` | R-style formula interface for GLMs |
| `bambi` | Bayesian regression with formula interface (wraps PyMC) |
| `pymc` | Full probabilistic programming (Bayesian models, MCMC) |

### Visualization

| Library | Role |
|---|---|
| `matplotlib` | Base plotting engine |
| `seaborn` | Statistical plots (boxplots, violin, regression) |
| `plotly` | Interactive plots (optional, for HTML/Jupyter output) |
| `pingouin` | Q-Q plots, effect size CI plots |

### Output Generation

| Library / Tool | Role |
|---|---|
| `pandoc` (CLI) | Markdown → PDF, LaTeX, DOCX |
| `python-pptx` | PowerPoint generation |
| `nbformat` + `nbconvert` | Jupyter Notebook creation and export |
| `jinja2` | Template rendering for report sections |

### LLM Integration

| Component | Role |
|---|---|
| Prompt templates (per mode) | Plain English / Statistician / Business / Academic output |
| Function calling / tool use | LLM routes to statistical functions |
| LangChain or custom agent loop | Orchestration of pipeline steps with memory |
| Context: test result JSON | Passed to LLM for explanation generation |

---

## Agent State Machine

```
States:
  IDLE
    → on data upload → DATA_LOADED
  DATA_LOADED
    → EDA complete → EDA_DONE
  EDA_DONE
    → missing data handled → MISSING_HANDLED
  MISSING_HANDLED
    → question confirmed → QUESTION_DEFINED
  QUESTION_DEFINED
    → assumptions checked → ASSUMPTIONS_DONE
  ASSUMPTIONS_DONE
    → test selected + confirmed → TEST_SELECTED
  TEST_SELECTED
    → test run → RESULTS_READY
  RESULTS_READY
    → effect sizes computed → EFFECT_SIZES_DONE
  EFFECT_SIZES_DONE
    → post-hoc (if needed) → POSTHOC_DONE
  POSTHOC_DONE
    → explanation generated → EXPLANATION_READY
  EXPLANATION_READY
    → output exported → DONE
```

The state machine ensures no step is skipped and allows the user to backtrack (e.g., change the explanation mode and re-export).

---

## Data Flow (JSON Schema)

The internal analysis object passed between pipeline steps:

```json
{
  "dataset": {
    "n_rows": 60,
    "n_cols": 5,
    "variables": [...]
  },
  "research_question": {
    "goal": "compare_groups",
    "outcome": "score",
    "groups": "condition",
    "n_groups": 2,
    "paired": false
  },
  "assumption_checks": {
    "normality": {"group_A": {"W": 0.97, "p": 0.43}, ...},
    "levene": {"F": 5.12, "p": 0.027},
    "verdict": "welch_t_recommended"
  },
  "test_result": {
    "test": "welch_t",
    "t": 2.87,
    "df": 52.4,
    "p": 0.006,
    "ci_95": [0.41, 2.33],
    "cohen_d": 0.71,
    "cohen_d_ci": [0.20, 1.21],
    "power_posthoc": 0.82
  },
  "explanation_mode": "plain_english",
  "output_format": "markdown"
}
```

---

## Configuration File (`costat_config.yaml`)

```yaml
defaults:
  alpha: 0.05
  power_target: 0.80
  explanation_mode: plain_english
  output_format: markdown
  normality_test: shapiro_wilk
  variance_test: levene
  posthoc_default: tukey_hsd
  posthoc_correction: holm
  effect_sizes: true
  bayesian: false

llm:
  provider: openai        # or "anthropic", "local"
  model: gpt-4o
  temperature: 0.1        # low temp for deterministic statistical interpretation

output:
  figures_dir: ./figures
  colorblind_palette: okabe_ito
  dpi: 300

r_integration:
  enabled: false          # set true if rpy2 installed
```

---

## Key Design Principles (Technical)

1. **Statistical logic is rule-based, not LLM-driven** — test selection and assumption checking never go through the LLM; they use deterministic Python code. LLM only handles language output.
2. **Reproducible by default** — every session writes three append-only JSONL logs: `session_<id>.jsonl` (turns + state), `api_<id>.jsonl` (every LLM call with token counts and latency), and `analysis_<id>.jsonl` (every statistical operation with inputs/outputs). See *Logging and Observability* section.
3. **User confirmed at key gates** — state machine halts and asks for confirmation at: question definition, assumption override, and explanation mode selection.
4. **R integration is optional** — Python-only is the default path. R is only invoked if the user asks for BayesFactor or lavaan-SEM.

---

## Agentic Execution Flow

This is the runtime loop — how the orchestrator actually moves through the pipeline, dispatches tools, calls the LLM, and surfaces confirmation gates to the user.

```
┌─────────────────────────────────────────────────────────────┐
│                      USER INTERFACE                         │
│         CLI (primary) — built with `rich`                   │
│         See [[CoStat - Interface]] for full CLI design      │
└──────────────────────────┬──────────────────────────────────┘
                           │  user message / file upload
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                   ORCHESTRATOR LOOP                         │
│                                                             │
│  1. Read current state from SessionState                    │
│  2. Determine next action via StateRouter                   │
│     (rule-based — NOT an LLM decision)                      │
│  3. Dispatch to Tool                                        │
│  4. Write tool result → SessionState + AnalysisLog          │
│  5. If gate reached → pause, ask user confirmation          │
│  6. If explanation needed → call LLM (log API call)         │
│  7. Write LLM output → SessionState + APILog                │
│  8. Emit response to user                                   │
│  9. Repeat from step 1                                      │
└─────────────────────────────────────────────────────────────┘
```

### Tool Dispatch Map

Each pipeline step is a deterministic Python tool. The orchestrator calls them in sequence; the LLM never calls them directly.

| State | Tool Called | Confirmation Gate? |
|---|---|---|
| `DATA_LOADED` | `run_eda()` | No |
| `EDA_DONE` | `handle_missing_data()` | ✅ Yes — user picks strategy |
| `MISSING_HANDLED` | `elicit_research_question()` | ✅ Yes — user confirms question card |
| `QUESTION_DEFINED` | `check_assumptions()` | No |
| `ASSUMPTIONS_DONE` | `select_test()` | ✅ Yes — show assumption results + recommendation |
| `TEST_SELECTED` | `run_test()` | No |
| `RESULTS_READY` | `compute_effect_sizes()` | No |
| `EFFECT_SIZES_DONE` | `run_posthoc()` (if needed) | No |
| `POSTHOC_DONE` | `run_power_analysis()` | No |
| `POWER_DONE` | `generate_explanation()` → **LLM call** | ✅ Yes — user picks mode |
| `EXPLANATION_READY` | `export_output()` | ✅ Yes — user picks format |

### LLM Call Policy

The LLM is called **only twice** in a normal run:

1. **Question Elicitation** (`elicit_research_question`) — LLM drives the guided dialogue to produce the question summary card. All turns are logged.
2. **Explanation Generation** (`generate_explanation`) — LLM receives the result JSON and renders it in the selected audience mode. Single call.

All other steps (EDA, assumption checks, test selection, test execution, effect sizes, post-hoc, power) are **deterministic Python** — no LLM involved.

---

## Logging and Observability

Every query, every LLM call, and every statistical operation is logged. Three append-only JSONL files are written to `./logs/` for each session.

### 1 · Session Log — `logs/session_<id>.jsonl`

One record per user turn. Captures the full conversation history and state transitions.

```json
{
  "ts": "2025-05-14T10:23:01.412Z",
  "session_id": "ses_a1b2c3",
  "turn": 4,
  "state_before": "EDA_DONE",
  "state_after": "MISSING_HANDLED",
  "user_input": "Use mean imputation for the two missing values in age.",
  "agent_response": "Done. 2 missing values in `age` filled with mean (34.7). ...",
  "tool_called": "handle_missing_data",
  "tool_args": {"strategy": "mean", "columns": ["age"]},
  "tool_result_summary": {"imputed": 2, "strategy": "mean"}
}
```

### 2 · API Log — `logs/api_<id>.jsonl`

One record per LLM API call. Used for cost tracking, debugging, and prompt auditing.

```json
{
  "ts": "2025-05-14T10:25:44.019Z",
  "session_id": "ses_a1b2c3",
  "call_id": "call_0012",
  "provider": "openai",
  "model": "gpt-4o",
  "purpose": "explanation_generation",
  "explanation_mode": "plain_english",
  "prompt_tokens": 842,
  "completion_tokens": 310,
  "total_tokens": 1152,
  "latency_ms": 1840,
  "estimated_cost_usd": 0.0058,
  "prompt_hash": "sha256:4f3a...",
  "response_preview": "Your two groups showed a statistically significant difference..."
}
```

> `prompt_hash` stores a SHA-256 of the full prompt for reproducibility — the raw prompt is **not** stored by default to keep log size manageable. Set `logging.store_full_prompts: true` in config to enable full prompt storage.

### 3 · Analysis Log — `logs/analysis_<id>.jsonl`

One record per statistical operation. The authoritative audit trail of every number produced.

```json
{
  "ts": "2025-05-14T10:26:01.882Z",
  "session_id": "ses_a1b2c3",
  "step": "run_test",
  "test": "welch_t",
  "inputs": {
    "group_col": "condition",
    "outcome_col": "score",
    "n_A": 30,
    "n_B": 30
  },
  "outputs": {
    "t": 2.87,
    "df": 52.4,
    "p": 0.006,
    "ci_95": [0.41, 2.33],
    "cohen_d": 0.71,
    "cohen_d_ci": [0.20, 1.21],
    "power_posthoc": 0.82
  },
  "assumption_overrides": [],
  "library": "pingouin",
  "function": "ttest"
}
```

### Session Index — `logs/sessions.jsonl`

A lightweight index file — one record per completed session — for quick lookup without scanning individual logs.

```json
{
  "session_id": "ses_a1b2c3",
  "started_at": "2025-05-14T10:20:00.000Z",
  "completed_at": "2025-05-14T10:31:15.000Z",
  "dataset_name": "survey_results.csv",
  "test_run": "welch_t",
  "final_state": "DONE",
  "total_turns": 11,
  "total_llm_calls": 2,
  "total_tokens": 2140,
  "total_cost_usd": 0.011
}
```

### Log Configuration (`costat_config.yaml` additions)

```yaml
logging:
  enabled: true
  log_dir: ./logs
  store_full_prompts: false     # set true to store raw LLM prompts (large)
  store_tool_inputs: true       # tool args (may contain data samples)
  rotate_after_mb: 50           # rotate log files after 50 MB
  retention_days: 90
```

---

## Related Notes

- [[CoStat - Requirements]] — functional requirements driving this architecture
- [[CoStat - Test Selection Logic]] — rule-based routing implemented here
- [[CoStat - Interface]] — CLI surface design, live status updates, confirmation gates
- [[CoStat - Output Formats]] — output generation layer
- [[CoStat - Explanation Modes]] — LLM prompt templates
