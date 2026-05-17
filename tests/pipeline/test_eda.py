import pandas as pd

from costat.pipeline.eda import detect_outliers, summarize_dataframe


def test_summarize_dataframe_and_flag_outliers() -> None:
    frame = pd.DataFrame({"score": [10, 11, 10, 12, 200], "group": ["A", "A", "B", "B", "A"]})

    summary = summarize_dataframe(frame)
    outliers = detect_outliers(frame["score"])

    assert round(summary["score"]["mean"], 2) == 48.6
    assert outliers["method"] == "iqr"
    assert outliers["flagged_indices"] == [4]