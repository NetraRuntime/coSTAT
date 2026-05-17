import pingouin as pg
import pandas as pd
from scipy import stats

from costat.pipeline.effects import cohens_d, cramers_v


def run_independent_t_test(frame: pd.DataFrame, outcome: str, group: str, equal_var: bool) -> dict[str, object]:
    groups = [series[outcome].tolist() for _, series in frame.groupby(group)]
    statistic, p_value = stats.ttest_ind(*groups, equal_var=equal_var)
    ci = pg.compute_esci(
        stat=cohens_d(groups[0], groups[1]),
        nx=len(groups[0]),
        ny=len(groups[1]),
        eftype="cohen",
    )
    return {
        "test": "independent_t_test" if equal_var else "welch_t_test",
        "statistic": float(statistic),
        "p_value": float(p_value),
        "ci_95": [float(ci[0]), float(ci[1])],
        "effect_size": {"cohens_d": cohens_d(groups[0], groups[1])},
    }


def run_one_way_anova(frame: pd.DataFrame, outcome: str, group: str) -> dict[str, object]:
    result = pg.anova(data=frame, dv=outcome, between=group, detailed=True)
    row = result.iloc[0]
    return {
        "test": "one_way_anova",
        "f": float(row["F"]),
        "p_value": float(row["p-unc"]),
        "eta_squared": float(row["np2"]),
    }


def run_chi_square(table: pd.DataFrame) -> dict[str, object]:
    chi2, p_value, _, expected = stats.chi2_contingency(table)
    return {
        "test": "chi_square",
        "chi2": float(chi2),
        "p_value": float(p_value),
        "expected": expected.tolist(),
        "effect_size": {"cramers_v": cramers_v(table.values)},
    }


def run_pearson(frame: pd.DataFrame, x: str, y: str) -> dict[str, object]:
    coefficient, p_value = stats.pearsonr(frame[x], frame[y])
    return {"test": "pearson", "r": float(coefficient), "p_value": float(p_value), "effect_size": float(coefficient)}