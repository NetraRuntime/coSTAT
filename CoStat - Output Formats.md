# CoStat - Output Formats

> Parent: [[CoStat]]
> See also: [[CoStat - Explanation Modes]], [[CoStat - Requirements]]
> Tags: `#costat` `#output` `#reporting`

---

## Available Output Formats

| Format | Default? | Best For |
|---|---|---|
| Markdown report | ✅ Yes | Obsidian, GitHub, general use |
| PDF | Optional | Sharing with non-technical stakeholders |
| LaTeX | Optional | Academic paper Methods/Results sections |
| PowerPoint (`.pptx`) | Optional | Presentations, executive briefings |
| Jupyter Notebook | Optional | Reproducible research, teaching |

---

## Standard Report Structure

Every report (regardless of format) follows this structure:

```
1. Research Question
2. Data Summary
   - Dataset overview (n, variables)
   - Variable types
   - Missing data summary
3. Exploratory Data Analysis
   - Descriptive statistics table
   - Key distributions / boxplots
4. Assumption Checks
   - Results table for each assumption
5. Main Results
   - Test chosen + rationale
   - Test statistic, df, p-value
   - Effect size with CI
   - Post-hoc comparisons (if applicable)
6. Visualizations
   - Primary result plot (boxplot, scatterplot, etc.)
   - Effect size visualization (forest plot, etc.)
7. Interpretation
   - In the selected Explanation Mode
8. Limitations
   - Sample size caveats
   - Violated assumptions noted
   - Scope of inference
```

---

## Format 1: Markdown Report (Default)

**Output**: Single `.md` file + `/figures/` subfolder with PNG plots

**Features**:
- Full wiki-link-compatible (Obsidian-safe)
- Tables rendered in GFM (GitHub Flavored Markdown)
- Math blocks via `$$...$$` (KaTeX/MathJax)
- Plots embedded as `![[figure_name.png]]` (Obsidian) or `![](figures/figure_name.png)` (standard)
- Collapsible sections using Obsidian `> [!note]` callouts

**Example snippet**:
```markdown
## Results

A Welch two-sample t-test indicated a significant difference between groups,
t(52.4) = 2.87, p = .006, d = 0.71, 95% CI [0.20, 1.21].

![[group_comparison.png]]

| | Treatment | Control |
|---|---|---|
| n | 32 | 28 |
| Mean (SD) | 24.6 (5.8) | 20.4 (6.2) |
```

---

## Format 2: PDF

**Generation**: Markdown → pandoc → PDF (via LaTeX engine)

**Features**:
- Proper rendering of all math via LaTeX
- APA-ready formatting option (custom pandoc template)
- Professional typography (no need to manually style)
- Charts embedded as high-DPI images (300 dpi)

**Usage**: `costat export --format pdf --apa`

---

## Format 3: LaTeX

**Output**: Standalone `results.tex` with:
- `\section{Methods}` and `\section{Results}` blocks ready to paste into existing LaTeX document
- All formulas in proper LaTeX math environments
- Tables in `tabular` or `booktabs` format
- `\cite{}` placeholders for key references (APA or author-year)

**Supports**: standard article class, `revtex`, `elsarticle` (Elsevier), APA7 (`apa7` package)

---

## Format 4: PowerPoint

**Generation**: Python `python-pptx` library

**Structure**:
- Slide 1: Title slide (research question)
- Slide 2: Key Finding (one sentence + primary effect size)
- Slide 3: Data Overview
- Slide 4: Main Result Visualization
- Slide 5: Effect Size + Interpretation
- Slide 6: Limitations & Next Steps

**Design**: Clean white/blue corporate template (swappable); all text in the selected [[CoStat - Explanation Modes|explanation mode]]

---

## Format 5: Jupyter Notebook

**Output**: `.ipynb` with interleaved narrative (Markdown cells) and reproducible code (Python cells)

**Structure**:
```python
# Cell 1: Imports + setup
import pandas as pd
import pingouin as pg
import matplotlib.pyplot as plt

# Cell 2: Data loading
df = pd.read_csv("data.csv")

# Cell 3: EDA
df.describe()

# Cell 4: Assumption checks
pg.normality(df['outcome'], group=df['group'])

# Cell 5: Main test
result = pg.ttest(df[df.group=='A']['outcome'],
                  df[df.group=='B']['outcome'])
result

# Cell 6: Effect size
# Cohen's d = ...

# Cell 7: Visualization
# Plot code

# Cell 8: Interpretation (Markdown)
# [Plain English / Statistician / etc. paragraph]
```

**Use case**: Reproducibility, teaching, sharing analysis with collaborators who want to re-run it.

---

## Visualization Inventory

CoStat automatically generates the following plots:

| Plot Type | Triggered By |
|---|---|
| Boxplot (with jitter) | Group comparison tests |
| Violin plot | Group comparison, large n |
| Scatterplot + regression line | Correlation / regression |
| Q-Q plot | Normality check |
| Residuals vs. fitted | Linear regression |
| Scale-location plot | Homoscedasticity check |
| Confusion matrix + ROC | Logistic regression |
| Bar chart with error bars | ANOVA, chi-square |
| Forest plot | Meta-analysis mode / effect size CIs |
| Power curve | Power analysis |
| Histogram + KDE | Univariate EDA |

All plots:
- Colorblind-safe palette (Okabe-Ito by default)
- Accessible labels and axis titles
- Optional annotation with effect size and p-value

---

## Related Notes

- [[CoStat - Explanation Modes]] — controls the prose tone in all formats
- [[CoStat - Requirements]] — output formats confirmed in requirements
- [[CoStat - Architecture]] — technical implementation (pandoc, python-pptx, PyMC)
