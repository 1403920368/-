from __future__ import annotations

import pandas as pd

from news_pipeline.network.monthly import build_monthly_pair_stats


def test_build_monthly_pair_stats_smoke() -> None:
    df = pd.DataFrame(
        {
            "publish_time": ["2025-01-03 10:00:00", "2025-01-07 09:00:00"],
            "stock_code_field": ["000001,000002", "000001,000002,000003"],
        }
    )
    out = build_monthly_pair_stats(df)
    assert not out.empty
    assert {"month", "stock_code_i", "stock_code_j", "co_mention_count"} <= set(out.columns)
