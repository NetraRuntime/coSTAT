import pandas as pd
from pandas.api.types import is_numeric_dtype


def detect_likert_columns(frame: pd.DataFrame) -> list[str]:
    columns: list[str] = []
    for column in frame.columns:
        series = frame[column].dropna()
        if not is_numeric_dtype(series):
            continue
        unique_values = set(series.astype(int).tolist())
        if unique_values and unique_values <= {1, 2, 3, 4, 5, 6, 7}:
            columns.append(column)
    return columns


def resolve_likert_policy(likert_columns: list[str], choose) -> dict[str, str]:
    return {column: choose(column) for column in likert_columns}