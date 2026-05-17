# CoStat - Post-hoc Tests

> Parent: [[CoStat]]
> Auto-triggered by: significant ANOVA or Kruskal-Wallis result
> Tags: `#costat` `#post-hoc` `#multiple-comparisons`

---

## Why Post-hoc Tests Are Needed

A significant ANOVA (F-test) only tells you that **some** group difference exists. It does not tell you **which pairs** differ. Post-hoc tests answer this by doing all pairwise comparisons while controlling for the inflated Type I error risk of multiple testing.

**Problem**: With $k$ groups, there are $\binom{k}{2} = k(k-1)/2$ pairwise comparisons. Running $m$ independent tests at $\alpha = 0.05$ gives a familywise error rate (FWER):

$$\text{FWER} = 1 - (1-\alpha)^m$$

For $k = 4$ groups: 6 comparisons → FWER = 0.26 without correction.

---

## Post-hoc Methods for Parametric ANOVA

### Tukey HSD (Honest Significant Difference)
*Default after significant one-way ANOVA*

- Controls FWER exactly for **all pairwise comparisons**
- Uses studentized range distribution ($q$)
- $$HSD = q_{\alpha, k, N-k} \cdot \sqrt{\frac{MS_\text{within}}{n}}$$
- For unequal $n$: Tukey-Kramer adjustment (uses harmonic mean of group sizes)
- **Best for**: comparing all possible pairs when no a priori hypotheses

### Bonferroni Correction
*Conservative; best for small number of planned comparisons*

- Adjusted $\alpha^* = \alpha / m$ per comparison
- Equivalently: multiply each p-value by $m$ (Bonferroni-adjusted p)
- **Advantage**: works for any test, not just pairwise means
- **Disadvantage**: overly conservative for many comparisons
- **Best for**: a priori planned comparisons (m ≤ 5)

### Holm-Bonferroni (Holm) Correction
*Step-down procedure; less conservative than Bonferroni*

1. Sort p-values: $p_{(1)} \leq p_{(2)} \leq \cdots \leq p_{(m)}$
2. For rank $i$: reject if $p_{(i)} \leq \alpha/(m-i+1)$
3. Stop at first non-rejection; retain all remaining

CoStat uses **Holm** as the default correction for multiple comparisons when not running ANOVA post-hoc.

### Scheffé Test
*Most conservative; designed for complex contrasts, not just pairwise*

- Protects FWER for **all possible linear contrasts** (not just pairwise)
- Test statistic: $F^* = (k-1) \cdot F_{\alpha, k-1, N-k}$
- **Use when**: testing contrasts defined after seeing data, or when hypotheses are complex (e.g., "average of groups 1&2 vs group 3")
- **Downside**: lowest power for simple pairwise tests

### Fisher's LSD
*Only appropriate after significant ANOVA (protected LSD)*

- Standard pairwise t-tests, no correction, using pooled $MS_\text{within}$
- **Only valid** if overall F is significant (Fisher's protection)
- **Appropriate for**: exactly 3 groups (with significant F, controls FWER well); unreliable for k > 3

---

## Post-hoc Methods for Nonparametric Tests

### Dunn's Test
*After significant Kruskal-Wallis*

- Pairwise comparisons using the normal approximation of rank-sum differences
- $$z_{ij} = \frac{|\bar{R}_i - \bar{R}_j|}{\sqrt{\frac{N(N+1)}{12}\left(\frac{1}{n_i} + \frac{1}{n_j}\right)}}$$
- Correction: Bonferroni (conservative) or Holm (recommended by CoStat)
- R: `dunn.test::dunn.test()` or `FSA::dunnTest()`; Python: `scikit_posthocs`

### Nemenyi Test
*After significant Friedman test*

- Analogous to Tukey HSD but for ranked repeated-measures data
- Uses critical difference based on studentized range distribution
- $$CD = q_\alpha \sqrt{\frac{k(k+1)}{6n}}$$
- Available via `scikit_posthocs.posthoc_nemenyi_friedman()`

### Pairwise Wilcoxon + Bonferroni/Holm
*Alternative after Friedman test*

- Wilcoxon signed-rank on each pair; p-values adjusted with Holm
- Less powerful than Nemenyi but more familiar to reviewers

---

## CoStat Default Behaviour

| Trigger | Default Post-hoc | Alternative Offered |
|---|---|---|
| Significant one-way ANOVA | Tukey HSD | Bonferroni, Holm, Scheffé, Fisher LSD |
| Significant two-way ANOVA | Tukey HSD (per factor) | Same as above |
| Significant repeated-measures ANOVA | Pairwise t-tests + Bonferroni | Holm |
| Significant Kruskal-Wallis | Dunn + Holm | Dunn + Bonferroni |
| Significant Friedman | Nemenyi | Pairwise Wilcoxon + Holm |

---

## Multiple Comparisons Explanation to User

CoStat explains multiple testing in plain language:

> "Since we compared 4 groups, there are 6 possible pairwise comparisons. Testing all 6 at α = 0.05 gives a 26% chance of at least one false positive by chance alone. Tukey's test controls this rate, so the adjusted results are more conservative than a standard t-test between each pair."

---

## Output Format

```
Post-hoc: Tukey HSD (α = 0.05)
─────────────────────────────────────────────────────
Comparison          Mean Diff    95% CI           p-adj    Sig
Group A − Group B   +4.2         [1.1, 7.3]       0.006    **
Group A − Group C   +1.8         [−1.2, 4.8]      0.321    ns
Group B − Group C   −2.4         [−5.5, 0.7]      0.173    ns
─────────────────────────────────────────────────────
Effect sizes (Cohen's d):
  A vs B: d = 0.81  [Large]
  A vs C: d = 0.38  [Small-Medium]
  B vs C: d = 0.44  [Small-Medium]
```

---

## Related Notes

- [[CoStat - Parametric Tests]] — ANOVA that triggers post-hoc
- [[CoStat - Nonparametric Tests]] — Kruskal-Wallis / Friedman
- [[CoStat - Effect Sizes]] — Cohen's d for each pairwise comparison
- [[STAT 404 - Design and Analysis of Experiments]] — post-hoc theory in designed experiments
- [[STAT 200 - Elementary Statistics for Applications]] — multiple comparisons intro
