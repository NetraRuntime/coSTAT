import pandas as pd

from costat.pipeline.posthoc import run_tukey_hsd


def test_run_tukey_hsd_returns_pairwise_rows() -> None:
    frame = pd.DataFrame(
        {
            "score": [1, 2, 3, 5, 6, 7, 10, 11, 12],
            "group": ["A"] * 3 + ["B"] * 3 + ["C"] * 3,
        }
    )

    result = run_tukey_hsd(frame, outcome="score", group="group")

    assert len(result) == 3