# CoStat - Bayesian Methods

> Parent: [[CoStat]]
> Status: **Optional / Advanced** — offered when relevant, not default
> Tags: `#costat` `#bayesian` `#advanced`

---

## When CoStat Offers Bayesian Analysis

CoStat offers Bayesian alternatives when any of the following apply:

1. **Small sample size** (n < 30): Bayesian credible intervals are valid even with small n; frequentist p-values can be misleading
2. **Prior knowledge available**: domain knowledge or pilot study data can be formally incorporated
3. **User wants to "accept" $H_0$**: frequentist tests cannot confirm $H_0$; Bayes factors can provide evidence *for* $H_0$
4. **Continuous evidence updating**: new data will be collected in batches; posterior becomes next prior
5. **User explicitly requests** "I want a Bayesian analysis"

---

## Bayes Factor (BF₁₀)

$$BF_{10} = \frac{P(\text{data} \mid H_1)}{P(\text{data} \mid H_0)}$$

**Interpretation (Jeffreys Scale)**:

| BF₁₀ | Evidence for H₁ |
|---|---|
| > 100 | Decisive |
| 30 – 100 | Very strong |
| 10 – 30 | Strong |
| 3 – 10 | Moderate |
| 1 – 3 | Anecdotal / weak |
| 1 | No evidence either way |
| 1/3 – 1 | Anecdotal evidence for H₀ |
| 1/10 – 1/3 | Moderate evidence for H₀ |
| < 1/10 | Strong evidence for H₀ |

> Note: $BF_{01} = 1/BF_{10}$ — evidence **for** the null.

---

## Bayesian t-test

Replaces independent / paired t-test with a Bayes factor approach.

**Default prior**: Cauchy prior on effect size $\delta$ with scale $r = \sqrt{2}/2$ (JZS prior, Rouder et al. 2009)

$$\delta \sim \text{Cauchy}(0, r)$$

**Output**:
- $BF_{10}$: evidence for $H_1$ (difference exists) vs $H_0$ (no difference)
- Posterior distribution of effect size $\delta$
- **Credible interval**: 95% highest density interval (HDI) for $\delta$

Python: `pingouin.bayesfactor_ttest()` | R: `BayesFactor::ttestBF()`

---

## Credible Intervals vs Confidence Intervals

| | Frequentist 95% CI | Bayesian 95% Credible Interval (HDI) |
|---|---|---|
| **Formal meaning** | 95% of such intervals contain the true parameter | 95% probability the parameter lies in this interval |
| **Intuitive meaning** | Hard to state directly about this specific interval | Directly probabilistic — matches intuition |
| **Prior dependence** | No prior needed | Depends on prior choice |
| **Small n behaviour** | Can be unreliable | Valid if prior is reasonable |

CoStat always explains the distinction when reporting a Bayesian CI.

---

## Conjugate Prior Families

For common models, conjugate priors allow closed-form posterior computation (no MCMC needed):

| Model | Prior | Posterior | Use Case |
|---|---|---|---|
| Binomial proportion | Beta($\alpha, \beta$) | Beta($\alpha + x, \beta + n - x$) | Survey proportions, A/B tests |
| Normal mean (σ known) | Normal($\mu_0, \sigma_0^2$) | Normal | Simple Bayesian t-test analogue |
| Poisson rate | Gamma($\alpha, \beta$) | Gamma($\alpha + \sum x, \beta + n$) | Count data |
| Normal mean + variance | Normal-Inverse-Gamma | Normal-Inverse-Gamma | Full Bayesian regression |

→ [[STAT 302 - Introduction to Probability]] (distribution families), [[STAT 305 - Introduction to Statistical Inference]] (Bayesian estimation theory)

---

## Bayesian Regression

**Model**: $y = \mathbf{x}^\top\boldsymbol{\beta} + \varepsilon$ with priors on $\boldsymbol{\beta}$

**Prior choices**:
- **Flat/improper prior** → posterior ∝ likelihood → results match OLS (default safe choice)
- **Normal prior** (Ridge-equivalent): $\beta_j \sim \mathcal{N}(0, \tau^2)$ → regularizes coefficients
- **Laplace prior** (LASSO-equivalent): $\beta_j \sim \text{Laplace}(0, b)$ → sparse solutions
- **Horseshoe prior**: modern sparse Bayesian regression

**Output**: posterior distributions for all $\beta_j$, posterior predictive distribution for new $y$.

Python: `PyMC` or `bambi` (formula interface like R's `lme4`).

---

## MCMC Sampling (Advanced)

For non-conjugate models, CoStat can invoke **Markov Chain Monte Carlo** via PyMC:

1. User specifies model structure
2. CoStat translates to PyMC model
3. NUTS sampler (No-U-Turn Sampler) runs
4. Output: trace plots, R̂ convergence diagnostics, posterior summaries

> CoStat checks: R̂ < 1.01 (convergence), effective sample size > 400 per parameter.

---

## Related Notes

- [[CoStat - Parametric Tests]] — Bayesian alternatives to each test
- [[CoStat - Effect Sizes]] — Bayesian credible intervals for effect sizes
- [[STAT 305 - Introduction to Statistical Inference]] — Bayesian estimation theory, posterior, conjugate priors
- [[STAT 302 - Introduction to Probability]] — prior distribution families
