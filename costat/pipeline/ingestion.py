from pathlib import Path

import pandas as pd
import pyreadstat
from pandas.api.types import is_bool_dtype, is_datetime64_any_dtype, is_numeric_dtype


def load_dataset(path: Path, sheet_name: str | None = None) -> pd.DataFrame:
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path, sheet_name=sheet_name)
    if suffix == ".sav":
        frame, _ = pyreadstat.read_sav(path)
        return frame
    raise ValueError(f"Unsupported file type: {suffix}")


def infer_variable_type(series: pd.Series, column_name: str) -> str:
    non_null = series.dropna()
    unique_count = non_null.nunique()
    lower_name = column_name.lower()
    if is_datetime64_any_dtype(series):
        return "date_time"
    if any(keyword in lower_name for keyword in ["rank", "level", "scale", "likert"]):
        return "ordinal"
    if unique_count == 2:
        return "binary"
    if is_bool_dtype(series):
        return "binary"
    if is_numeric_dtype(series):
        integer_like = bool(non_null.empty or (non_null.astype(int) == non_null).all())
        if integer_like and unique_count <= 7 and set(non_null.astype(int)) <= {1, 2, 3, 4, 5, 6, 7}:
            return "ordinal"
        if integer_like and (non_null >= 0).all() and unique_count > 7:
            return "count"
        if unique_count > 20:
            return "continuous"
        if not integer_like:
            return "continuous"
        return "categorical"
    return "categorical"


def profile_dataset(frame: pd.DataFrame) -> dict[str, dict[str, object]]:
    profile: dict[str, dict[str, object]] = {}
    for column in frame.columns:
        series = frame[column]
        profile[column] = {
            "dtype": str(series.dtype),
            "variable_type": infer_variable_type(series, column),
            "unique_count": int(series.nunique(dropna=True)),
            "missing_count": int(series.isna().sum()),
            "sample_values": series.dropna().head(5).tolist(),
        }
    return profile