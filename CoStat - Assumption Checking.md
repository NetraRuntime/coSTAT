# CoStat - Assumption Checking

> Parent: [[CoStat]]
> Triggered by: [[CoStat - Test Selection Logic]]
> Tags: `#costat` `#assumptions` `#diagnostics`

---

## Purpose

Every parametric test relies on assumptions. CoStat checks these formally, reports results, and presents alternatives — but **the user makes the final decision** on whether to proceed.

---

## Assumptions Checked by Test

### t-tests (Independent, Paired, One-sample)

| Assumption | Test Used | Threshold |
|---|---|---|
| **Normality** of outcome (or differences) | Shapiro-Wilk (n ≤ 50), Kolmogorov-Smirnov (n > 50) | p < 0.05 → flag |
| **Equal variances** (independent only) | Levene's test | p < 0.05 → use Welch t-test |
| **Independence** of observations | Contextual check + Durbin-Watson (if suspected autocorrelation) | — |

> **Note**: t-test is robust to mild non-normality when n ≥ 30 (CLT). CoStat notes this when flagging. → [[STAT 200 - Elementary Statistics for Applications]]

**Alternatives if assumptions violated**:
- Non-normality → Mann-Whitney U / Wilcoxon signed-rank → [[CoStat - Nonparametric Tests]]
- Heteroscedasticity → Welch's t-test (already robust option)

---

### ANOVA (One-way, Two-way)

| Assumption | Test Used | Alternative if Violated |
|---|---|---|
| **Normality** of residuals | Shapiro-Wilk on residuals, Q-Q plot | Kruskal-Wallis (one-way), transformation |
| **Homogeneity of variance** | Levene's test, Bartlett's test (sensitive to non-normality) | Welch ANOVA, Kruskal-Wallis |
| **Independence** | Design-based; flagged if repeated measures detected | Repeated-measures ANOVA |

---

### Repeated-Measures ANOVA

| Assumption | Test Used | Correction if Violated |
|---|---|---|
| **Sphericity** | Mauchly's test | Greenhouse-Geisser ε correction, Huynh-Feldt |
| **Normality** of differences | Shapiro-Wilk per condition pair | Friedman test |
| **Independence** of subjects | Contextual | — |

> Greenhouse-Geisser used by default when Mauchly's p < 0.05. → [[STAT 404 - Design and Analysis of Experiments]]

---

### Chi-Square Test

| Assumption | Rule | Alternative if Violated |
|---|---|---|
| **Expected cell counts ≥ 5** | Computed from marginals: $E_{ij} = (R_i \times C_j)/N$ | Fisher's exact test |
| **Independence** of observations | Design check | — |
| **No zero cells** in expected | Same | Merge categories or Fisher's |

---

### Pearson Correlation

| Assumption | Test Used | Alternative |
|---|---|---|
| **Bivariate normality** | Shapiro-Wilk on both variables | Spearman's $\rho$ or Kendall's $\tau$ |
| **Linearity** | Scatterplot visual | Spearman (captures monotonic), transformation |

---

### Regression (Linear)

| Assumption | Diagnostic | Action if Violated |
|---|---|---|
| **Linearity** | Residuals vs. fitted plot | Polynomial terms, transformations |
| **Normality of residuals** | Q-Q plot, Shapiro-Wilk on residuals | Robust regression, bootstrapped CIs |
| **Homoscedasticity** | Scale-location plot, Breusch-Pagan test | Weighted least squares, heteroscedasticity-robust SEs |
| **Independence** | Durbin-Watson (autocorrelation), ACF of residuals | Time series model instead |
| **No multicollinearity** | VIF > 10 → severe; VIF > 5 → moderate | Ridge regression, remove/combine predictors |
| **Influential points** | Cook's distance > 1 → investigate | Sensitivity analysis |

→ [[STAT 306 - Finding Relationships in Data]], [[STAT 300 - Intermediate Statistics for Applications]]

---

## Normality Tests: Detail

| Test | Best For | Key Note |
|---|---|---|
| **Shapiro-Wilk** | n ≤ 50 (most powerful small-sample test) | Recommended default |
| **Kolmogorov-Smirnov** | Continuous data with known parameters; large n | Use Lilliefors correction for estimated params |
| **Anderson-Darling** | Emphasis on tails; sensitive to departures there | Available on request |
| **D'Agostino-Pearson** | Based on skewness + kurtosis | Good complement to Shapiro-Wilk |

> Q-Q plot is **always generated** alongside formal normality tests. The plot is often more informative than the p-value alone.

---

## Homogeneity of Variance Tests: Detail

| Test | Characteristic |
|---|---|
| **Levene's test** | Based on absolute deviations from group medians; robust to non-normality |
| **Bartlett's test** | More powerful but sensitive to non-normality — only use if normality holds |
| **Fligner-Killeen** | Nonparametric; use when non-normality is severe |

CoStat defaults to **Levene's test**.

---

## Reporting Format

Assumption check results are always reported **before** the main test:

```
Assumption Checks
─────────────────────────────────────────────────────
Test: Independent-samples t-test

✓ Normality (Group A): Shapiro-Wilk W = 0.97, p = 0.43
✓ Normality (Group B): Shapiro-Wilk W = 0.96, p = 0.31
✗ Equal variances:     Levene's F(1,58) = 5.12, p = 0.027

→ Recommendation: Use Welch t-test (does not assume equal variances)
   Proceed with Welch t-test? [Yes / Use standard t-test anyway / Switch to Mann-Whitney]
─────────────────────────────────────────────────────
```

---

## Related Notes

- [[CoStat - Test Selection Logic]] — assumption results gate test selection
- [[CoStat - Parametric Tests]] — tests with assumptions checked here
- [[CoStat - Nonparametric Tests]] — fallback when assumptions fail
- [[STAT 200 - Elementary Statistics for Applications]] — classical assumption framework
- [[STAT 404 - Design and Analysis of Experiments]] — sphericity, homogeneity in designed experiments
- [[STAT 306 - Finding Relationships in Data]] — regression diagnostic theory
