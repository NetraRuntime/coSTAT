# CoStat - Effect Sizes

> Parent: [[CoStat]]
> Policy: **Always reported alongside p-values — mandatory, not optional**
> Tags: `#costat` `#effect-size` `#reporting`

---

## Why Effect Sizes Are Mandatory

A p-value tells you **if** an effect exists (given sample size). An effect size tells you **how large** it is. With large n, even trivial effects become statistically significant. CoStat always reports both.

> "Statistical significance is not the same as practical significance." — Cohen (1988)

---

## Effect Sizes by Test

### t-tests → Cohen's d

$$d = \frac{\bar{x}_1 - \bar{x}_2}{s_\text{pooled}}, \quad s_\text{pooled} = \sqrt{\frac{(n_1-1)s_1^2 + (n_2-1)s_2^2}{n_1+n_2-2}}$$

**One-sample**: $d = (\bar{x} - \mu_0)/s$
**Paired**: $d = \bar{d}/s_d$
**Welch (unequal n/var)**: Hedges' $g$ preferred (bias-corrected $d$):
$$g = d \cdot \left(1 - \frac{3}{4(n_1+n_2-2)-1}\right)$$

| Magnitude | Cohen's d |
|---|---|
| Small | 0.2 |
| Medium | 0.5 |
| Large | 0.8 |

---

### ANOVA → η², partial η², ω²

**Eta-squared** (overall):
$$\eta^2 = \frac{SS_\text{effect}}{SS_\text{total}}$$
Interpretation: proportion of total variance explained. Biased upward; not comparable across studies.

**Partial eta-squared** (removes other effects):
$$\eta^2_p = \frac{SS_\text{effect}}{SS_\text{effect} + SS_\text{error}}$$

**Omega-squared** (less biased; preferred for inference):
$$\omega^2 = \frac{SS_\text{effect} - df_\text{effect} \cdot MS_\text{error}}{SS_\text{total} + MS_\text{error}}$$

| Magnitude | η² / ω² |
|---|---|
| Small | 0.01 |
| Medium | 0.06 |
| Large | 0.14 |

**Cohen's f** (used in power analysis):
$$f = \sqrt{\frac{\eta^2}{1 - \eta^2}}$$

| Magnitude | f |
|---|---|
| Small | 0.10 |
| Medium | 0.25 |
| Large | 0.40 |

---

### Chi-Square → Cramér's V, Phi

**Phi** (2×2 tables only):
$$\phi = \sqrt{\frac{\chi^2}{N}}$$

**Cramér's V** (general $r \times c$):
$$V = \sqrt{\frac{\chi^2/N}{\min(r-1, c-1)}}$$

| Magnitude | V (2 df) | V (3 df) | V (4 df) |
|---|---|---|---|
| Small | 0.07 | 0.06 | 0.05 |
| Medium | 0.21 | 0.17 | 0.15 |
| Large | 0.35 | 0.29 | 0.25 |

*Cohen (1988) benchmarks vary by df — CoStat reports the appropriate one.*

---

### Correlation → r (Pearson or Spearman)

$r$ is itself the effect size. No transformation needed.

| Magnitude | |r| |
|---|---|
| Small | 0.1 |
| Medium | 0.3 |
| Large | 0.5 |

---

### Nonparametric Tests → Rank-Biserial r

**Mann-Whitney**:
$$r = 1 - \frac{2U}{n_1 n_2} \quad \in [-1, 1]$$

**Wilcoxon signed-rank**:
$$r = \frac{Z}{\sqrt{N}}$$

**Kruskal-Wallis**:
$$\eta^2_H = \frac{H - k + 1}{N - k}$$

---

### Regression → R², Adjusted R², f²

**R²**: proportion of variance in Y explained by model
$$R^2 = 1 - \frac{SS_\text{res}}{SS_\text{tot}} = \frac{SS_\text{reg}}{SS_\text{tot}}$$

**Adjusted R²** (penalizes for p):
$$R^2_\text{adj} = 1 - \frac{(1-R^2)(n-1)}{n-p-1}$$

**Cohen's f²** (for local effect of a predictor set):
$$f^2 = \frac{R^2_\text{full} - R^2_\text{reduced}}{1 - R^2_\text{full}}$$

| Magnitude | f² |
|---|---|
| Small | 0.02 |
| Medium | 0.15 |
| Large | 0.35 |

---

### Logistic Regression → Odds Ratio, AUC

**Odds Ratio**:
$$OR = e^{\hat{\beta}_j}$$
- OR = 1: no association
- OR > 1: positive association
- OR < 1: negative / protective association
- Always report 95% CI: $e^{\hat{\beta}_j \pm 1.96 \cdot SE(\hat{\beta}_j)}$

**AUC** (Area Under ROC Curve): overall classification power
- AUC = 0.5: random classifier
- AUC = 1.0: perfect classifier
- Reported alongside McFadden's pseudo-$R^2$

---

## Confidence Intervals for Effect Sizes

CoStat reports 95% CI for all effect sizes using:
- **Noncentral distributions** (exact): for Cohen's d (noncentralt), η² (noncentral F)
- **Bootstrap** (percentile): when exact methods unavailable

---

## Related Notes

- [[CoStat - Parametric Tests]] — tests that produce d, η², r
- [[CoStat - Nonparametric Tests]] — rank-biserial r
- [[CoStat - Regression Methods]] — R², OR, f²
- [[CoStat - Power Analysis]] — effect size is the primary input
- [[STAT 200 - Elementary Statistics for Applications]] — introduced concept
- [[STAT 305 - Introduction to Statistical Inference]] — estimator theory
