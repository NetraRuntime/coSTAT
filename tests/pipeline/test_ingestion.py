from pathlib import Path

import pandas as pd

from costat.pipeline.ingestion import infer_variable_type, load_dataset, profile_dataset


def test_load_dataset_and_profile_csv(tmp_path: Path) -> None:
    csv_path = tmp_path / "sample.csv"
    pd.DataFrame(
        {
            "score": [1.2, 2.4, 3.8],
            "group": ["A", "B", "A"],
            "likert_item": [1, 2, 5],
        }
    ).to_csv(csv_path, index=False)

    frame = load_dataset(csv_path)
    profile = profile_dataset(frame)

    assert list(frame.columns) == ["score", "group", "likert_item"]
    assert profile["score"]["variable_type"] == "continuous"
    assert profile["group"]["variable_type"] == "binary"
    assert infer_variable_type(frame["likert_item"], "likert_item") == "ordinal"