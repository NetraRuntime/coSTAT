import numpy as np
import pandas as pd
from pandas.api.types import is_numeric_dtype


def summarize_dataframe(frame: pd.DataFrame) -> dict[str, dict[str, object]]:
    summary: dict[str, dict[str, object]] = {}
    for column in frame.columns:
        series = frame[column].dropna()
        if is_numeric_dtype(series):
            summary[column] = {
                "n": int(series.count()),
                "mean": float(series.mean()),
                "median": float(series.median()),
                "std": float(series.std(ddof=1)),
                "min": float(series.min()),
                "max": float(series.max()),
                "q1": float(series.quantile(0.25)),
                "q3": float(series.quantile(0.75)),
                "skew": float(series.skew()),
                "kurtosis": float(series.kurtosis()),
            }
        else:
            counts = series.value_counts(dropna=False)
            summary[column] = {
                "n": int(series.count()),
                "unique": int(series.nunique()),
                "mode": counts.index[0] if not counts.empty else None,
                "frequencies": counts.to_dict(),
            }
    return summary


def detect_outliers(series: pd.Series) -> dict[str, object]:
    clean = series.dropna()
    q1 = clean.quantile(0.25)
    q3 = clean.quantile(0.75)
    iqr = q3 - q1
    lower = q1 - (1.5 * iqr)
    upper = q3 + (1.5 * iqr)
    flagged = clean[(clean < lower) | (clean > upper)].index.tolist()
    if flagged:
        return {"method": "iqr", "flagged_indices": flagged}
    z_scores = (clean - clean.mean()) / clean.std(ddof=1)
    return {"method": "z_score", "flagged_indices": clean[np.abs(z_scores) > 3].index.tolist()}