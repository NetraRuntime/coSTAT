# CoStat - Regression Methods

> Parent: [[CoStat]]
> See also: [[CoStat - Assumption Checking]], [[CoStat - Effect Sizes]]
> Tags: `#costat` `#regression` `#glm`

---

## Regression in CoStat: Scope

User confirmed scope (v1):
- **Linear regression** (simple and multiple)
- **Logistic regression** (binary, multinomial, ordinal)
- **Poisson regression** (count data)
- **Negative binomial regression** (overdispersed count data)

All are unified under the **Generalized Linear Model (GLM)** framework. → [[STAT 306 - Finding Relationships in Data]]

---

## Simple Linear Regression

**Model**: $y = \beta_0 + \beta_1 x + \varepsilon, \quad \varepsilon \sim \mathcal{N}(0, \sigma^2)$

**OLS Estimates**:
$$\hat{\beta}_1 = \frac{\sum(x_i - \bar{x})(y_i - \bar{y})}{\sum(x_i - \bar{x})^2} = r \cdot \frac{s_y}{s_x}, \quad \hat{\beta}_0 = \bar{y} - \hat{\beta}_1\bar{x}$$

**Inference**:
- $t$-test for $\beta_1$: $t = \hat{\beta}_1 / SE(\hat{\beta}_1) \sim t_{n-2}$
- ANOVA table for overall F-test

**Effect size**: $R^2 = r^2$ (simple case) → [[CoStat - Effect Sizes]]

---

## Multiple Linear Regression

**Model**: $\mathbf{y} = \mathbf{X}\boldsymbol{\beta} + \boldsymbol{\varepsilon}$

**OLS**:
$$\hat{\boldsymbol{\beta}} = (\mathbf{X}^\top\mathbf{X})^{-1}\mathbf{X}^\top\mathbf{y}$$

**CoStat Diagnostics** (automatic):

| Diagnostic | Tool | Threshold |
|---|---|---|
| Residual normality | Shapiro-Wilk on residuals, Q-Q plot | p < 0.05 → flag |
| Homoscedasticity | Residuals vs. fitted, Breusch-Pagan | p < 0.05 → flag |
| Multicollinearity | VIF per predictor | VIF > 5 moderate, > 10 severe |
| Influential points | Cook's distance | $D > 4/n$ → investigate |
| Autocorrelation | Durbin-Watson | d < 1.5 or > 2.5 → flag |
| Linearity | Component + residual plots | Visual |

**Effect size**: $R^2$, Adjusted $R^2$, partial $\eta^2$ per predictor → [[CoStat - Effect Sizes]]

**Remedies surfaced to user**:
- VIF violation → suggest Ridge/LASSO → [[STAT 301 - Statistical Modelling for Data Science]]
- Heteroscedasticity → offer HC-robust standard errors (sandwich estimator)
- Non-normality of residuals → offer bootstrap CIs

---

## Binary Logistic Regression

**Outcome**: Binary (0/1)
**Model**: $\text{logit}(p) = \ln\frac{p}{1-p} = \beta_0 + \beta_1 x_1 + \cdots + \beta_p x_p$

$$\hat{p} = \frac{e^{\mathbf{x}^\top\hat{\boldsymbol{\beta}}}}{1 + e^{\mathbf{x}^\top\hat{\boldsymbol{\beta}}}}$$

**Key Outputs**:
- Coefficient $\hat{\beta}_j$ → exponentiate to get **Odds Ratio**: $OR_j = e^{\hat{\beta}_j}$
- 95% CI for OR: $e^{\hat{\beta}_j \pm 1.96 \cdot SE}$
- Wald test (per coefficient), likelihood ratio test (overall model)
- McFadden's pseudo-$R^2 = 1 - \ln\hat{L}_\text{full}/\ln\hat{L}_\text{null}$

**Model fit**:
- Hosmer-Lemeshow goodness-of-fit test (caution: sensitive to grouping)
- Confusion matrix, ROC curve, AUC

---

## Multinomial Logistic Regression

**Outcome**: Unordered categorical with $K > 2$ levels (baseline = reference category)

**Model**: For category $k$ vs. reference $K$:
$$\ln\frac{P(Y=k)}{P(Y=K)} = \mathbf{x}^\top\boldsymbol{\beta}_k$$

- $K-1$ sets of coefficients estimated simultaneously
- Relative Risk Ratios (RRR) = $e^{\hat{\beta}_k}$
- Overall model chi-square test; per-predictor tests

---

## Ordinal Logistic Regression (Proportional Odds)

**Outcome**: Ordered categories (e.g., Likert composites, severity levels)

**Model**: Cumulative logit model
$$\ln\frac{P(Y \leq j)}{P(Y > j)} = \alpha_j - \boldsymbol{\beta}^\top\mathbf{x}$$

**Proportional Odds Assumption**:
- Same $\boldsymbol{\beta}$ for all thresholds
- Tested with Brant test: $H_0$ = proportional odds holds
- Violation → consider partial proportional odds or multinomial logistic

**Output**: OR interpreted as "odds of being in a lower category or below vs above"

---

## Poisson Regression

**Outcome**: Count data (non-negative integers, no theoretical upper bound)
**When**: Modeling rates or event counts; variance ≈ mean

**Model**: $\ln(\mu) = \beta_0 + \beta_1 x_1 + \cdots + \beta_p x_p$, where $\mu = E[Y]$

- Coefficients → **Incidence Rate Ratios** (IRR) = $e^{\hat{\beta}_j}$
- **Offset**: include $\ln(t)$ to model rates per unit exposure time
- **Check overdispersion**: $\phi = \text{Deviance}/df$ (expect ≈ 1)
- $\phi > 1.5$ → switch to Negative Binomial

---

## Negative Binomial Regression

**Outcome**: Overdispersed count data ($\text{Var}(Y) > E[Y]$)
**When**: Poisson residual deviance >> degrees of freedom

**Model**: Extends Poisson by adding a random effect for the rate:
$$\text{Var}(Y) = \mu + \mu^2/\theta$$

- $\theta$ (dispersion parameter) estimated from data; $\theta \to \infty$ collapses to Poisson
- Same interpretation as Poisson (IRRs = $e^{\hat{\beta}}$)
- Vuong test: compare Poisson vs NegBin (or use AIC/BIC)

---

## GLM Summary Table

| Outcome Type | Distribution | Link | CoStat Method |
|---|---|---|---|
| Continuous | Normal | Identity | Linear regression |
| Binary | Binomial | Logit | Logistic regression |
| Unordered K-class | Multinomial | Logit | Multinomial logistic |
| Ordered K-class | Multinomial | Cumulative logit | Ordinal logistic |
| Count (equi-dispersed) | Poisson | Log | Poisson regression |
| Count (overdispersed) | Neg. Binomial | Log | NegBin regression |

---

## Model Selection

CoStat uses these criteria (reported side-by-side):

| Criterion | Formula | Use |
|---|---|---|
| AIC | $-2\ln L + 2p$ | Balance fit and parsimony; lower is better |
| BIC | $-2\ln L + p\ln n$ | Heavier penalty for parameters; prefer in large n |
| Adjusted R² | See [[CoStat - Effect Sizes]] | Linear regression only |
| Likelihood Ratio Test | $\chi^2 = -2(\ln L_0 - \ln L_1)$ | Compare nested models |

---

## Related Notes

- [[CoStat - Assumption Checking]] — regression diagnostic pre-checks
- [[CoStat - Effect Sizes]] — R², OR, f²
- [[CoStat - Test Selection Logic]] — routes here for prediction questions
- [[STAT 300 - Intermediate Statistics for Applications]] — multiple regression intro
- [[STAT 306 - Finding Relationships in Data]] — GLM theory, hat matrix
- [[STAT 301 - Statistical Modelling for Data Science]] — regularization for regression
- [[STAT 406 - Methods for Statistical Learning]] — predictive framing, ridge, LASSO
