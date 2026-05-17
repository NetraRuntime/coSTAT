import pandas as pd

from costat.pipeline.regression import run_linear_regression


def test_run_linear_regression_returns_coefficients_and_r_squared() -> None:
    frame = pd.DataFrame({"y": [1, 2, 3, 4, 5], "x": [2, 4, 6, 8, 10]})

    result = run_linear_regression(frame, formula="y ~ x")

    assert "params" in result
    assert "r_squared" in result