# CoStat - Parametric Tests

> Parent: [[CoStat]]
> Gated by: [[CoStat - Assumption Checking]]
> See also: [[CoStat - Nonparametric Tests]], [[CoStat - Effect Sizes]], [[CoStat - Post-hoc Tests]]
> Tags: `#costat` `#parametric` `#hypothesis-testing`

---

## One-Sample t-test

**Question**: Is the population mean equal to a specified value $\mu_0$?

$$t = \frac{\bar{x} - \mu_0}{s/\sqrt{n}}, \quad df = n-1$$

- Output: t-statistic, df, p-value (two-tailed default), 95% CI for $\mu$
- Effect size: Cohen's $d = (\bar{x} - \mu_0)/s$ → [[CoStat - Effect Sizes]]
- Power: → [[CoStat - Power Analysis]]

---

## Independent-Samples t-test

**Question**: Do two independent groups have the same population mean?

**Welch t-test** (default — does not assume equal variances):
$$t = \frac{\bar{x}_1 - \bar{x}_2}{\sqrt{s_1^2/n_1 + s_2^2/n_2}}, \quad df = \text{Welch-Satterthwaite}$$

$$df = \frac{(s_1^2/n_1 + s_2^2/n_2)^2}{\frac{(s_1^2/n_1)^2}{n_1-1} + \frac{(s_2^2/n_2)^2}{n_2-1}}$$

**Pooled t-test** (if Levene's p ≥ 0.05):
$$t = \frac{\bar{x}_1 - \bar{x}_2}{s_p\sqrt{1/n_1 + 1/n_2}}, \quad s_p^2 = \frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1+n_2-2}$$

- Effect size: Cohen's $d$ → [[CoStat - Effect Sizes]]
- Assumption check: [[CoStat - Assumption Checking]] (normality, Levene's test)

---

## Paired t-test

**Question**: Is there a mean difference between two related measurements?

$$d_i = x_{1i} - x_{2i}, \quad t = \frac{\bar{d}}{s_d/\sqrt{n}}, \quad df = n-1$$

- Reduces to one-sample t-test on differences
- Effect size: Cohen's $d = \bar{d}/s_d$
- Assumption check: normality of **differences** (not raw scores)

---

## One-Way ANOVA

**Question**: Do 3+ independent groups have the same population mean?

$$F = \frac{MS_\text{between}}{MS_\text{within}} = \frac{SS_B/(k-1)}{SS_W/(N-k)} \sim F_{k-1,\, N-k}$$

| Source | SS | df | MS | F |
|---|---|---|---|---|
| Between groups | $SS_B = \sum n_i(\bar{x}_i - \bar{x})^2$ | $k-1$ | $MS_B$ | $F$ |
| Within groups | $SS_W = \sum\sum(x_{ij}-\bar{x}_i)^2$ | $N-k$ | $MS_W$ | — |
| Total | $SS_T$ | $N-1$ | — | — |

- Significant F → post-hoc tests → [[CoStat - Post-hoc Tests]]
- Effect size: $\eta^2 = SS_B/SS_T$, $\omega^2$ → [[CoStat - Effect Sizes]]
- Assumption check: [[CoStat - Assumption Checking]] (normality, Levene's)

---

## Two-Way ANOVA

**Question**: Effects of two factors A, B, and their interaction $A \times B$?

$$SS_T = SS_A + SS_B + SS_{AB} + SS_E$$

| Source | df |
|---|---|
| Factor A | $a-1$ |
| Factor B | $b-1$ |
| A × B | $(a-1)(b-1)$ |
| Error | $ab(n-1)$ |

- CoStat generates an **interaction plot** (parallel lines → no interaction; non-parallel → interaction)
- Significant interaction → main effects interpreted conditionally (simple main effects)
- Effect sizes: partial $\eta^2$ per effect → [[CoStat - Effect Sizes]]

---

## Repeated-Measures ANOVA

**Question**: Do means differ across 3+ repeated conditions within the same subjects?

- Model: decomposes variance into between-subjects, within-subjects (condition), and error
- **Sphericity** checked via Mauchly's test → [[CoStat - Assumption Checking]]
- Sphericity violated → Greenhouse-Geisser correction applied (ε reported)
- Post-hoc: pairwise t-tests with Bonferroni or Tukey correction → [[CoStat - Post-hoc Tests]]
- Effect size: partial $\eta^2$, $\omega^2_p$ → [[CoStat - Effect Sizes]]

---

## Pearson Correlation

**Question**: Is there a linear association between two continuous variables?

$$r = \frac{\sum(x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum(x_i-\bar{x})^2 \cdot \sum(y_i-\bar{y})^2}}$$

- t-test for $H_0: \rho = 0$: $t = r\sqrt{(n-2)/(1-r^2)} \sim t_{n-2}$
- 95% CI via Fisher's z-transformation: $z = \frac{1}{2}\ln\frac{1+r}{1-r}$, $SE(z) = 1/\sqrt{n-3}$
- Effect size: $r$ itself (small = 0.1, medium = 0.3, large = 0.5) → [[CoStat - Effect Sizes]]
- Assumption: bivariate normality; linear relationship → [[CoStat - Assumption Checking]]

---

## Chi-Square Tests

### Goodness-of-Fit
**Question**: Does the distribution match expected proportions?

$$\chi^2 = \sum_{i=1}^k \frac{(O_i - E_i)^2}{E_i}, \quad df = k-1$$

### Test of Independence
**Question**: Are two categorical variables independent?

$$\chi^2 = \sum_{i,j} \frac{(O_{ij} - E_{ij})^2}{E_{ij}}, \quad E_{ij} = \frac{R_i \cdot C_j}{N}, \quad df = (r-1)(c-1)$$

- Effect size: Cramér's V → [[CoStat - Effect Sizes]]
- Small expected counts → Fisher's exact test recommended → [[CoStat - Nonparametric Tests]]

---

## Output Format (Standard)

Every test result card includes:

```
Test: Welch Two-Sample t-test
──────────────────────────────────────────────────
n₁ = 32, n₂ = 28
t(52.4) = 2.87,  p = 0.006  (two-tailed)
95% CI for μ₁ − μ₂: [0.41, 2.33]

Effect Size:
  Cohen's d = 0.71  [95% CI: 0.20, 1.21]
  Magnitude: Medium-Large

Power (post hoc): 0.82  (α = 0.05)

Assumptions:
  ✓ Normality (Group A): SW p = 0.21
  ✓ Normality (Group B): SW p = 0.14
  ✗ Equal variances: Levene p = 0.03 → Welch correction applied
──────────────────────────────────────────────────
```

---

## Related Notes

- [[CoStat - Assumption Checking]] — gates parametric tests
- [[CoStat - Nonparametric Tests]] — fallback when assumptions fail
- [[CoStat - Effect Sizes]] — always reported alongside p-values
- [[CoStat - Post-hoc Tests]] — follows significant ANOVA
- [[CoStat - Power Analysis]] — post hoc and a priori power
- [[STAT 200 - Elementary Statistics for Applications]] — core test theory
- [[STAT 404 - Design and Analysis of Experiments]] — ANOVA in designed experiments
