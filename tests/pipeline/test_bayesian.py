from costat.pipeline.bayesian import run_bayesian_ttest


def test_run_bayesian_ttest_returns_bayes_factor() -> None:
    result = run_bayesian_ttest([1, 2, 3], [2, 3, 4])
    assert "bf10" in result