import pandas as pd
import statsmodels.formula.api as smf


def run_linear_regression(frame: pd.DataFrame, formula: str) -> dict[str, object]:
    model = smf.ols(formula=formula, data=frame).fit()
    return {
        "test": "linear_regression",
        "params": model.params.to_dict(),
        "p_values": model.pvalues.to_dict(),
        "r_squared": float(model.rsquared),
        "adjusted_r_squared": float(model.rsquared_adj),
    }


def run_binary_logistic(frame: pd.DataFrame, formula: str) -> dict[str, object]:
    model = smf.logit(formula=formula, data=frame).fit(disp=False)
    return {
        "test": "binary_logistic_regression",
        "params": model.params.to_dict(),
        "odds_ratios": model.params.map(lambda value: float(pd.np.exp(value))).to_dict(),
        "pseudo_r_squared": float(model.prsquared),
    }


def run_poisson_regression(frame: pd.DataFrame, formula: str) -> dict[str, object]:
    model = smf.poisson(formula=formula, data=frame).fit(disp=False)
    return {"test": "poisson_regression", "params": model.params.to_dict(), "deviance": float(model.deviance)}


def run_negative_binomial_regression(frame: pd.DataFrame, formula: str) -> dict[str, object]:
    model = smf.negativebinomial(formula=formula, data=frame).fit(disp=False)
    return {"test": "negative_binomial_regression", "params": model.params.to_dict(), "aic": float(model.aic)}