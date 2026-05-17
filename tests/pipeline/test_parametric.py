import pandas as pd

from costat.pipeline.parametric import run_independent_t_test


def test_run_independent_t_test_returns_p_value_and_ci() -> None:
    frame = pd.DataFrame(
        {
            "score": [10, 11, 12, 20, 21, 22],
            "group": ["A", "A", "A", "B", "B", "B"],
        }
    )

    result = run_independent_t_test(frame, outcome="score", group="group", equal_var=False)

    assert "p_value" in result
    assert "ci_95" in result
    assert "effect_size" in result