import math

import numpy as np
from scipy import stats


def cohens_d(group_a, group_b) -> float:
    a = np.asarray(group_a, dtype=float)
    b = np.asarray(group_b, dtype=float)
    pooled = math.sqrt((((len(a) - 1) * a.var(ddof=1)) + ((len(b) - 1) * b.var(ddof=1))) / (len(a) + len(b) - 2))
    return float((a.mean() - b.mean()) / pooled)


def cramers_v(table) -> float:
    matrix = np.asarray(table, dtype=float)
    chi2 = stats.chi2_contingency(matrix, correction=False)[0]
    n = matrix.sum()
    min_dim = min(matrix.shape[0] - 1, matrix.shape[1] - 1)
    return float(math.sqrt((chi2 / n) / min_dim))