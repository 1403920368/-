from __future__ import annotations

import argparse

from news_pipeline.config import load_config
from news_pipeline.ingest.readers import read_news_file
from news_pipeline.clean.schema import normalize_columns
from news_pipeline.network.monthly import build_monthly_pair_stats


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--input", required=True)
    args = parser.parse_args()

    cfg = load_config(args.config)
    raw = read_news_file(args.input, sheet_name=cfg["input"].get("sheet_name"))
    norm = normalize_columns(raw, cfg["schema"])
    pairs = build_monthly_pair_stats(norm)
    print(pairs.head())


if __name__ == "__main__":
    main()

