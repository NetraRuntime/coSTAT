import pingouin as pg
from scipy import stats


def run_bayesian_ttest(group_a, group_b) -> dict[str, object]:
    statistic, _ = stats.ttest_ind(group_a, group_b, equal_var=False)
    bf10 = pg.bayesfactor_ttest(float(statistic), len(group_a), len(group_b), paired=False)
    return {"test": "bayesian_t_test", "bf10": float(bf10)}