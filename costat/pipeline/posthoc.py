import pandas as pd
import pingouin as pg
import scikit_posthocs as sp


def run_tukey_hsd(frame: pd.DataFrame, outcome: str, group: str) -> list[dict[str, object]]:
    result = pg.pairwise_tukey(data=frame, dv=outcome, between=group)
    return result.to_dict(orient="records")


def run_dunn(frame: pd.DataFrame, outcome: str, group: str) -> pd.DataFrame:
    return sp.posthoc_dunn(frame, val_col=outcome, group_col=group, p_adjust="holm")