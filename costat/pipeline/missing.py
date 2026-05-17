import pandas as pd
from sklearn.experimental import enable_iterative_imputer  # noqa: F401
from sklearn.impute import IterativeImputer, SimpleImputer


def profile_missingness(frame: pd.DataFrame) -> dict[str, dict[str, object]]:
    report: dict[str, dict[str, object]] = {}
    row_count = len(frame)
    for column in frame.columns:
        missing_count = int(frame[column].isna().sum())
        percent = (missing_count / row_count) * 100 if row_count else 0.0
        mechanism = "mcar" if percent < 5 else "mar"
        report[column] = {
            "missing_count": missing_count,
            "missing_percent": round(percent, 2),
            "pattern": mechanism,
        }
    return report


def apply_missing_strategy(frame: pd.DataFrame, strategy_by_column: dict[str, str]) -> pd.DataFrame:
    filled = frame.copy()
    for column, strategy in strategy_by_column.items():
        if strategy == "drop":
            filled = filled[filled[column].notna()]
            continue
        if strategy == "mice":
            imputer = IterativeImputer(random_state=42)
            numeric_columns = filled.select_dtypes(include=["number"]).columns
            filled[numeric_columns] = imputer.fit_transform(filled[numeric_columns])
            continue
        if strategy == "mean":
            imputer = SimpleImputer(strategy="mean")
        elif strategy == "median":
            imputer = SimpleImputer(strategy="median")
        else:
            imputer = SimpleImputer(strategy="most_frequent")
        filled[[column]] = imputer.fit_transform(filled[[column]])
    return filled.reset_index(drop=True)