import pandas as pd
from scipy import stats
from statsmodels.stats.outliers_influence import variance_inflation_factor


def check_independent_t_assumptions(frame: pd.DataFrame, outcome: str, group: str) -> dict[str, object]:
    groups = [series[outcome].dropna() for _, series in frame.groupby(group)]
    normality = {}
    for label, series in frame.groupby(group):
        values = series[outcome].dropna()
        stat, p_value = stats.shapiro(values)
        normality[str(label)] = {"test": "shapiro_wilk", "statistic": float(stat), "p_value": float(p_value)}
    levene_stat, levene_p = stats.levene(*groups)
    return {
        "normality": normality,
        "homogeneity": {
            "test": "levene",
            "statistic": float(levene_stat),
            "p_value": float(levene_p),
            "passed": bool(levene_p >= 0.05),
        },
    }


def calculate_vif(frame: pd.DataFrame) -> dict[str, float]:
    numeric = frame.select_dtypes(include=["number"]).dropna()
    return {
        column: float(variance_inflation_factor(numeric.values, index))
        for index, column in enumerate(numeric.columns)
    }