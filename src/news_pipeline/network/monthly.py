from __future__ import annotations

from itertools import combinations

import pandas as pd


def build_monthly_pair_stats(df: pd.DataFrame) -> pd.DataFrame:
    if "publish_time" not in df.columns or "stock_code_field" not in df.columns:
        raise ValueError("Expected columns 'publish_time' and 'stock_code_field' in normalized data.")

    work = df.copy()
    work["publish_time"] = pd.to_datetime(work["publish_time"], errors="coerce")
    work = work.dropna(subset=["publish_time"])
    work["month"] = work["publish_time"].dt.to_period("M").astype(str)

    records: list[dict] = []
    for _, row in work.iterrows():
        raw_codes = row.get("stock_code_field")
        if pd.isna(raw_codes):
            continue
        codes = sorted({c.strip() for c in str(raw_codes).split(",") if c.strip()})
        for i, j in combinations(codes, 2):
            records.append({"month": row["month"], "stock_code_i": i, "stock_code_j": j, "count": 1})

    if not records:
        return pd.DataFrame(columns=["month", "stock_code_i", "stock_code_j", "co_mention_count"])

    out = pd.DataFrame(records)
    out = (
        out.groupby(["month", "stock_code_i", "stock_code_j"], as_index=False)["count"]
        .sum()
        .rename(columns={"count": "co_mention_count"})
    )
    return out

