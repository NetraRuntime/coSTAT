# CoStat - Nonparametric Tests

> Parent: [[CoStat]]
> Triggered by: [[CoStat - Test Selection Logic]] (assumption failure or ordinal data)
> See also: [[CoStat - Parametric Tests]]
> Tags: `#costat` `#nonparametric`

---

## When Nonparametric Tests Are Used

1. Normality assumption violated (Shapiro-Wilk p < 0.05) and n is small
2. Data is ordinal or user chose ordinal treatment for Likert → [[CoStat - Likert Scale Handling]]
3. Presence of severe outliers that cannot be removed
4. User explicitly requests nonparametric analysis

> Note: Nonparametric ≠ "assumption-free." They assume independence and, for location tests, exchangeability/symmetry.

---

## Mann-Whitney U Test
*Nonparametric alternative to the independent-samples t-test*

**Question**: Do two independent groups come from the same distribution (specifically, does one tend to have larger values)?

$$U_1 = n_1 n_2 + \frac{n_1(n_1+1)}{2} - R_1$$

where $R_1$ = sum of ranks for group 1 in the combined ranking.

- $H_0$: The distributions are equal (or equivalently, P(X > Y) = 0.5)
- Test statistic: $z = (U - \mu_U)/\sigma_U$ for large samples
- Effect size: rank-biserial correlation $r = 1 - \frac{2U}{n_1 n_2}$ → [[CoStat - Effect Sizes]]

---

## Wilcoxon Signed-Rank Test
*Nonparametric alternative to the paired t-test or one-sample t-test*

**Question**: Do paired differences (or a single sample) tend to be positive or negative?

1. Compute differences $d_i = x_{1i} - x_{2i}$; drop zeros
2. Rank $|d_i|$
3. $W^+ = \sum \text{ranks of positive differences}$
4. Under $H_0$: $W^+ \sim$ symmetric distribution with mean $n(n+1)/4$

- Large-sample: $z = (W^+ - \mu_{W^+})/\sigma_{W^+}$
- Effect size: matched-pairs rank-biserial correlation

---

## Kruskal-Wallis Test
*Nonparametric alternative to one-way ANOVA*

**Question**: Do 3+ independent groups differ in their central tendency?

1. Rank all $N$ observations combined
2. Compute sum of ranks per group $R_i$
3. $$H = \frac{12}{N(N+1)}\sum_{i=1}^k \frac{R_i^2}{n_i} - 3(N+1)$$
4. $H \sim \chi^2_{k-1}$ under $H_0$ (large sample)

- Significant Kruskal-Wallis → Dunn's test post-hoc → [[CoStat - Post-hoc Tests]]
- Effect size: $\eta^2_H = (H - k + 1)/(N - k)$ → [[CoStat - Effect Sizes]]

---

## Friedman Test
*Nonparametric alternative to repeated-measures ANOVA*

**Question**: Do 3+ repeated conditions differ within subjects?

1. Rank observations within each subject (row)
2. Compute mean rank per condition
3. $$\chi^2_r = \frac{12}{nk(k+1)}\sum_{j=1}^k R_j^2 - 3n(k+1)$$

- $\chi^2_r \sim \chi^2_{k-1}$ under $H_0$
- Post-hoc: pairwise Wilcoxon signed-rank with Bonferroni/Holm correction
- Effect size: Kendall's W (concordance coefficient) = $\chi^2_r / [n(k-1)]$

---

## Spearman Rank Correlation
*Nonparametric alternative to Pearson r*

**Question**: Is there a monotonic association between two variables?

$$r_s = 1 - \frac{6\sum d_i^2}{n(n^2-1)}$$

where $d_i$ = difference between ranks of $x_i$ and $y_i$.

- Equivalent to Pearson r on ranks
- Hypothesis test: $t = r_s\sqrt{(n-2)/(1-r_s^2)} \sim t_{n-2}$
- More robust to outliers than Pearson; captures any monotonic relationship
- Effect size: $r_s$ itself (same benchmarks as Pearson)

---

## Kendall's τ (Tau)
*Alternative to Spearman; more interpretable for small samples*

$$\tau = \frac{C - D}{\frac{1}{2}n(n-1)}$$

where $C$ = concordant pairs, $D$ = discordant pairs.

- **Concordant pair**: ranks of both variables move in same direction
- More conservative than Spearman (smaller absolute value expected)
- Better for tied data; preferred in social sciences for small n
- $\tau_b$: ties correction

---

## Fisher's Exact Test
*Exact alternative to chi-square for small expected cell counts*

**Question**: Are two categorical variables independent in a 2×2 (or small) table?

$$p = \frac{\binom{R_1}{a}\binom{R_2}{c}}{\binom{N}{a+c}} = \frac{(R_1!)(R_2!)(C_1!)(C_2!)}{N! \cdot a! \cdot b! \cdot c! \cdot d!}$$

- Computes exact probability of observed table and all more extreme tables
- No large-sample approximation needed
- CoStat extends to $r \times c$ tables via network algorithm (Freeman-Halton extension)
- Effect size: odds ratio $OR = (ad)/(bc)$ for 2×2 tables

---

## Permutation Tests
*General simulation-based approach (from [[STAT 201 - Statistical Inference for Data Science]])*

**When used**: Any scenario where parametric assumptions fail and no standard nonparametric test applies.

**Algorithm**:
1. Compute observed test statistic $T_\text{obs}$
2. Shuffle group labels (or resample) $B = 9999$ times
3. Compute $T^*_b$ each time
4. p-value $= \frac{\#\{|T^*_b| \geq |T_\text{obs}|\}}{B}$

CoStat offers permutation testing as an **Advanced option** for any two-group comparison.

---

## Related Notes

- [[CoStat - Parametric Tests]] — parametric counterparts
- [[CoStat - Effect Sizes]] — effect sizes specific to rank-based tests
- [[CoStat - Post-hoc Tests]] — Dunn's test after Kruskal-Wallis
- [[CoStat - Assumption Checking]] — routes here when assumptions fail
- [[STAT 300 - Intermediate Statistics for Applications]] — introduced nonparametric methods
- [[STAT 201 - Statistical Inference for Data Science]] — permutation testing framework
