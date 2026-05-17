import pandas as pd

from costat.pipeline.missing import apply_missing_strategy, profile_missingness


def test_profile_missingness_and_apply_mean_imputation() -> None:
    frame = pd.DataFrame({"score": [1.0, None, 3.0], "group": ["A", "A", "B"]})

    report = profile_missingness(frame)
    filled = apply_missing_strategy(frame, {"score": "mean", "group": "mode"})

    assert report["score"]["missing_count"] == 1
    assert filled["score"].isna().sum() == 0