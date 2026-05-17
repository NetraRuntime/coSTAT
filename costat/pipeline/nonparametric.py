import pandas as pd
from scipy import stats


def run_mann_whitney(frame: pd.DataFrame, outcome: str, group: str) -> dict[str, object]:
    groups = [series[outcome].tolist() for _, series in frame.groupby(group)]
    statistic, p_value = stats.mannwhitneyu(groups[0], groups[1], alternative="two-sided")
    effect = 1 - ((2 * statistic) / (len(groups[0]) * len(groups[1])))
    return {
        "test": "mann_whitney_u",
        "u": float(statistic),
        "p_value": float(p_value),
        "effect_size": {"rank_biserial_r": float(effect)},
    }


def run_wilcoxon_signed_rank(before, after) -> dict[str, object]:
    statistic, p_value = stats.wilcoxon(before, after)
    return {"test": "wilcoxon_signed_rank", "w": float(statistic), "p_value": float(p_value)}


def run_kruskal_wallis(frame: pd.DataFrame, outcome: str, group: str) -> dict[str, object]:
    groups = [series[outcome].tolist() for _, series in frame.groupby(group)]
    statistic, p_value = stats.kruskal(*groups)
    return {"test": "kruskal_wallis", "h": float(statistic), "p_value": float(p_value)}


def run_friedman(*conditions) -> dict[str, object]:
    statistic, p_value = stats.friedmanchisquare(*conditions)
    return {"test": "friedman", "chi2": float(statistic), "p_value": float(p_value)}


def run_spearman(frame: pd.DataFrame, x: str, y: str) -> dict[str, object]:
    rho, p_value = stats.spearmanr(frame[x], frame[y])
    return {"test": "spearman", "rho": float(rho), "p_value": float(p_value), "effect_size": float(rho)}


def run_fisher_exact(table) -> dict[str, object]:
    odds_ratio, p_value = stats.fisher_exact(table)
    return {"test": "fisher_exact", "odds_ratio": float(odds_ratio), "p_value": float(p_value)}