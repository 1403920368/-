from __future__ import annotations

import pandas as pd


def normalize_columns(df: pd.DataFrame, schema: dict) -> pd.DataFrame:
    reverse = {v: k for k, v in schema.items() if v}
    keep = [v for v in schema.values() if v and v in df.columns]
    out = df[keep].rename(columns=reverse).copy()
    return out

