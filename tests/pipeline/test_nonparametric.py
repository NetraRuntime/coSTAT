import pandas as pd

from costat.pipeline.nonparametric import run_mann_whitney, run_spearman


def test_nonparametric_tests_return_expected_keys() -> None:
    frame = pd.DataFrame(
        {
            "score": [1, 2, 3, 8, 9, 10],
            "group": ["A", "A", "A", "B", "B", "B"],
            "x": [1, 2, 3, 4, 5, 6],
            "y": [2, 4, 6, 8, 10, 12],
        }
    )

    mann_whitney = run_mann_whitney(frame, outcome="score", group="group")
    spearman = run_spearman(frame, x="x", y="y")

    assert "effect_size" in mann_whitney
    assert spearman["rho"] == 1.0