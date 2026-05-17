# CoStat - Interface

> Parent: [[CoStat]]
> See also: [[CoStat - Architecture]], [[CoStat - Output Formats]], [[CoStat - Explanation Modes]]
> Tags: `#costat` `#interface` `#cli`

---

## Primary Surface: CLI

CoStat's primary interface is a **terminal CLI** built with [`rich`](https://github.com/Textualize/rich). Every pipeline step emits a live status update — the user always knows what the agent is doing, what it found, and when it needs input.

**Entry point:**
```bash
costat analyze data.csv
costat analyze data.csv --mode statistician --output pdf
costat replay ses_a1b2c3          # re-run a logged session
costat logs                       # browse past sessions
```

---

## Live Status Updates

The CLI never goes silent while the agent is running. Every background step emits real-time output using `rich.live.Live` with a spinner and step label. When a step completes, the spinner resolves to a result line.

### Status line format

```
⠋  Running Shapiro-Wilk normality test...          ← spinner (in progress)
✓  Normality  PASS   W = 0.97   p = 0.430          ← resolved (pass)
✗  Homogeneity  FAIL   F = 5.12   p = 0.027        ← resolved (fail → triggers warning)
```

### Example: full pipeline run in the terminal

```
CoStat  v1.0  ·  session ses_a1b2c3
────────────────────────────────────────────────────────
✓  Data loaded          survey_results.csv   60 rows · 5 cols
⠸  Running EDA...
✓  EDA complete         3 continuous · 1 binary · 1 categorical

  ┌─ Missing Data ─────────────────────────────────────────┐
  │  age     2 missing  (3.3%)                             │
  │  score   0 missing                                     │
  │                                                        │
  │  Strategy?  [1] Mean  [2] Median  [3] Drop  [4] MICE  │
  └────────────────────────────────────────────────────────┘
  > 1

✓  Missing data handled   2 values imputed (mean)

⠴  Eliciting research question...
  [Agent]  What is your outcome variable?
  > score
  [Agent]  Are you comparing groups, or looking for a relationship?
  > comparing groups
  [Agent]  How many groups? Are measurements paired?
  > 2 groups, independent

  ┌─ Research Question ────────────────────────────────────┐
  │  Goal:     Compare group means                        │
  │  Outcome:  score  (continuous)                        │
  │  Groups:   condition  (2 levels: A, B)                │
  │  Paired:   No                                         │
  │  Confirm?  [Y/n]                                      │
  └────────────────────────────────────────────────────────┘
  > y

✓  Question confirmed

⠦  Checking assumptions...
✓  Normality  group A   PASS   W = 0.97   p = 0.430
✓  Normality  group B   PASS   W = 0.95   p = 0.281
✗  Homogeneity of variance   FAIL   F = 5.12   p = 0.027

  ┌─ Assumption Warning ───────────────────────────────────┐
  │  Levene's test failed (p = .027).                     │
  │  Recommended: Welch t-test (does not assume equal σ)  │
  │                                                        │
  │  Proceed with Welch?  [Y]  or switch to Mann-Whitney? │
  └────────────────────────────────────────────────────────┘
  > y

✓  Test selected: Welch two-sample t-test

⠏  Running Welch t-test...
✓  Test complete

  ┌─ Results ──────────────────────────────────────────────┐
  │  Welch t-test: score ~ condition                      │
  │  t(52.4) = 2.87   p = .006   95% CI [0.41, 2.33]     │
  │                                                        │
  │  Effect size                                          │
  │  Cohen's d = 0.71  (medium)  95% CI [0.20, 1.21]     │
  │                                                        │
  │  Post-hoc power = 0.82                                │
  └────────────────────────────────────────────────────────┘

⠧  Generating explanation...

  ┌─ Select explanation mode ──────────────────────────────┐
  │  [1] Plain English (default)                          │
  │  [2] Statistician                                     │
  │  [3] Business                                         │
  │  [4] Academic / APA                                   │
  └────────────────────────────────────────────────────────┘
  > 1

  ─── Interpretation ─────────────────────────────────────
  The treatment group scored significantly higher than the
  control group (t = 2.87, p = .006). The effect was medium
  in size (d = 0.71), meaning the difference is practically
  meaningful, not just statistically detectable. The study
  had 82% power to detect this effect — good statistical
  sensitivity.
  ────────────────────────────────────────────────────────

  ┌─ Export ───────────────────────────────────────────────┐
  │  [1] Markdown (default)  [2] PDF  [3] LaTeX           │
  │  [4] PowerPoint          [5] Jupyter  [6] Skip        │
  └────────────────────────────────────────────────────────┘
  > 1

✓  Report saved   ./output/costat_ses_a1b2c3.md
✓  Session logged  ./logs/session_ses_a1b2c3.jsonl

CoStat  ·  Done  ·  11 turns  ·  2 LLM calls  ·  ~$0.01
```

---

## Step-by-Step CLI Rendering

| Pipeline Step | Rendering | Gate? |
|---|---|---|
| Data load | Progress bar (file read) → summary line | No |
| EDA | Spinner → 1-line summary (rows, col types) | No |
| Missing data | Table of missing counts → strategy menu | ✅ User picks strategy |
| Question elicitation | Streaming LLM dialogue → question summary card | ✅ User confirms card |
| Assumption checks | Spinner per test → PASS/FAIL result lines | No |
| Test selection | Decision + rationale line → override option if assumption failed | ✅ If assumption violated |
| Run test | Spinner → results panel (t/F/χ², df, p, CI) | No |
| Effect sizes | Appended to results panel | No |
| Post-hoc | Spinner → pairwise comparison table | No |
| Power analysis | Appended to results panel | No |
| Bayesian (optional) | Spinner → Bayes factor line | No |
| Explanation | Mode selector → LLM streams to console | ✅ User picks mode |
| Export | Format selector → spinner → filepath | ✅ User picks format |

---

## Rich Components Used

| Component | Purpose |
|---|---|
| `rich.live.Live` | Wraps the entire pipeline — swaps spinner for result line on completion |
| `rich.progress.Progress` | File read progress bar, export progress bar |
| `rich.spinner.Spinner` | Per-step background activity indicator |
| `rich.panel.Panel` | Confirmation gates, result cards, warnings |
| `rich.table.Table` | Descriptive stats, assumption results, pairwise post-hoc |
| `rich.console.Console` | All terminal output — respects `NO_COLOR` env var |
| `rich.prompt.Prompt` / `Confirm` | User text input and yes/no gates |
| `rich.text.Text` + styles | PASS = green, FAIL = red/yellow, values = bold |

---

## Background Agent Updates — Implementation Pattern

Each pipeline step runs in a thread. The `Live` context re-renders the status line every 100 ms until the step completes.

```python
from rich.live import Live
from rich.spinner import Spinner
from rich.text import Text

def run_step_with_live(label: str, fn: callable) -> any:
    spinner = Spinner("dots", text=Text(f"  {label}...", style="dim"))
    with Live(spinner, refresh_per_second=10, transient=True):
        result = fn()
    return result
```

On completion, the transient spinner is replaced by a permanent status line:

```python
console.print(f"[green]✓[/green]  {label:<24} {result_summary}")
```

On failure or warning:

```python
console.print(f"[yellow]✗[/yellow]  {label:<24} [yellow]{warning_summary}[/yellow]")
```

---

## Confirmation Gate Pattern

Gates pause the orchestrator and wait for user input before advancing state.

```python
from rich.panel import Panel
from rich.prompt import Prompt

def assumption_gate(assumption_result: dict) -> str:
    panel = Panel(
        f"[yellow]Levene's test failed[/yellow] (p = {assumption_result['p']:.3f})\n"
        f"Recommended: [bold]Welch t-test[/bold]\n\n"
        f"Proceed with Welch?  [bold][Y][/bold]  or switch to Mann-Whitney?",
        title="⚠ Assumption Warning",
        border_style="yellow"
    )
    console.print(panel)
    return Prompt.ask(">", choices=["y", "mann-whitney"], default="y")
```

---

## Session Footer

Every completed session prints a summary footer:

```
CoStat  ·  Done  ·  11 turns  ·  2 LLM calls  ·  ~$0.01
```

If the session ends in an error or user abort:

```
CoStat  ·  Aborted at ASSUMPTION_DONE  ·  session saved  ·  ses_a1b2c3
```

Aborted sessions are saved and can be resumed:

```bash
costat resume ses_a1b2c3
```

---

## CLI Flags

```
costat analyze <file>
  --mode        plain|statistician|business|academic   (explanation mode)
  --output      md|pdf|latex|pptx|ipynb                (export format)
  --alpha       float  (default 0.05)
  --no-bayesian                                         (skip Bayesian step)
  --no-color                                            (disable rich styling)
  --log-dir     path  (override log directory)
  --config      path  (override costat_config.yaml)

costat resume <session_id>
costat replay  <session_id>   (re-run with same inputs, no prompts)
costat logs                   (list past sessions)
costat logs <session_id>      (show full session log)
```
