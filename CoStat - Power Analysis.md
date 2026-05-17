# CoStat - Power Analysis

> Parent: [[CoStat]]
> See also: [[CoStat - Effect Sizes]], [[CoStat - Parametric Tests]]
> Tags: `#costat` `#power` `#sample-size`

---

## Four Quantities; Know Three, Solve for One

$$\alpha \quad \leftrightarrow \quad \text{Power} (1-\beta) \quad \leftrightarrow \quad n \quad \leftrightarrow \quad \delta \text{ (effect size)}$$

| Quantity | Symbol | Typical Default |
|---|---|---|
| Type I error rate | $\alpha$ | 0.05 |
| Type II error rate | $\beta$ | 0.20 (power = 0.80) |
| Sample size per group | $n$ | Solve for this (a priori) |
| Standardized effect size | $\delta$ or $d$ or $f$ | From literature or pilot study |

Changing one quantity forces a trade-off with the others.

---

## A Priori Power Analysis
*"How large does my sample need to be?"*

Run **before** data collection. CoStat prompts:
1. What test are you planning? (routes to test-specific formula)
2. What effect size do you expect? (from literature, pilot data, or Cohen's conventions)
3. What $\alpha$ level? (default 0.05)
4. What desired power? (default 0.80; 0.90 for clinical/high-stakes)

---

## Post Hoc Power Analysis
*"Given my sample, what power did I have?"*

Run **after** analysis. Inputs: observed $n$, observed effect size, $\alpha$.

> ⚠️ **Warning CoStat shows**: "Post hoc power calculated from the observed effect size is circular reasoning ('observed power'). It is more informative to report the effect size with 95% CI. Post hoc power is provided for completeness, but interpret with caution."

---

## Power Formulas by Test

### One-Sample t-test

$$n = \frac{(z_{\alpha/2} + z_\beta)^2}{d^2}$$

Exact: use noncentral $t$ distribution with $\lambda = d\sqrt{n}$.

### Two-Sample t-test (equal n)

$$n_\text{per group} = \frac{2(z_{\alpha/2} + z_\beta)^2}{d^2}$$

Exact: noncentral $t$, $\lambda = d\sqrt{n/2}$.

### Paired t-test

Same as one-sample t-test on differences; $d = \bar{\mu}_d / \sigma_d$.

### One-Way ANOVA

Non-centrality parameter:
$$\lambda = n \cdot k \cdot f^2, \quad f = \sqrt{\frac{\eta^2}{1 - \eta^2}}$$

Power = $P(F_{k-1,\, N-k}(\lambda) > F_{\text{crit}})$ under noncentral F.

→ [[STAT 404 - Design and Analysis of Experiments]]

### Chi-Square Tests

$$n = \frac{(z_{\alpha/2} + z_\beta)^2}{w^2}, \quad w = \phi \text{ or } V$$

Exact: noncentral chi-square, $\lambda = n \cdot w^2$.

### Pearson / Spearman Correlation

$$n = \frac{(z_{\alpha/2} + z_\beta)^2}{(z_r)^2} + 3, \quad z_r = \frac{1}{2}\ln\frac{1+|r|}{1-|r|}$$

### Linear Regression (Overall $R^2$)

$$n = \frac{f^2 + 1}{f^2} \cdot \frac{(z_{\alpha/2}+z_\beta)^2}{1} + p + 1$$

where $f^2 = R^2 / (1 - R^2)$.

---

## Cohen's Conventions (When No Prior Data)

Use only when no literature or pilot data is available. These are population-level benchmarks, not ideal targets.

| Effect Size Metric | Small | Medium | Large |
|---|---|---|---|
| Cohen's $d$ | 0.2 | 0.5 | 0.8 |
| Cohen's $f$ | 0.10 | 0.25 | 0.40 |
| Cohen's $w$ | 0.10 | 0.30 | 0.50 |
| Pearson $r$ | 0.10 | 0.30 | 0.50 |
| Cohen's $f^2$ | 0.02 | 0.15 | 0.35 |

---

## Sensitivity Analysis

CoStat generates a power curve: plots power vs. n for the specified test and $\alpha$, highlighting the minimum n for power = 0.80 and power = 0.90.

**Particularly useful when**: the researcher must justify sample size in a grant application or ethics board submission.

---

## Minimum Detectable Effect (MDE)

For a fixed n and $\alpha$:
$$MDE = \text{smallest effect size detectable at 80\% power given actual sample}$$

CoStat reports the MDE alongside post hoc power when n is fixed by practical constraints.

---

## Related Notes

- [[CoStat - Effect Sizes]] — inputs to power analysis (d, f, w, r)
- [[CoStat - Parametric Tests]] — tests being powered
- [[STAT 404 - Design and Analysis of Experiments]] — power for designed experiments, non-centrality λ
- [[STAT 305 - Introduction to Statistical Inference]] — Type I/II error theory, Neyman-Pearson framework
