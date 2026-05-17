import pandas as pd

from costat.pipeline.likert import detect_likert_columns, resolve_likert_policy


def test_detect_likert_columns_and_record_policy() -> None:
    frame = pd.DataFrame({"satisfaction": [1, 2, 3, 4, 5], "score": [10, 11, 12, 13, 14]})

    detected = detect_likert_columns(frame)
    policy = resolve_likert_policy(detected, choose=lambda column: "ordinal")

    assert detected == ["satisfaction"]
    assert policy["satisfaction"] == "ordinal"