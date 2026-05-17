import pandas as pd

from costat.pipeline.assumptions import check_independent_t_assumptions


def test_check_independent_t_assumptions_returns_normality_and_variance_results() -> None:
    frame = pd.DataFrame(
        {
            "score": [10, 11, 12, 13, 14, 20, 21, 22, 23, 24],
            "group": ["A"] * 5 + ["B"] * 5,
        }
    )

    result = check_independent_t_assumptions(frame, outcome="score", group="group")

    assert "normality" in result
    assert "homogeneity" in result