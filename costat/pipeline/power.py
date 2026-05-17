from statsmodels.stats.power import TTestIndPower


def sample_size_two_sample_t(effect_size: float, alpha: float, power: float) -> float:
    solver = TTestIndPower()
    return float(solver.solve_power(effect_size=effect_size, alpha=alpha, power=power))


def posthoc_power_two_sample_t(effect_size: float, alpha: float, n_per_group: int) -> float:
    solver = TTestIndPower()
    return float(solver.power(effect_size=effect_size, alpha=alpha, nobs1=n_per_group, ratio=1.0))