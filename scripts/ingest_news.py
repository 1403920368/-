from __future__ import annotations

import argparse
from pathlib import Path

from news_pipeline.config import load_config
from news_pipeline.ingest.readers import read_news_file
from news_pipeline.clean.schema import normalize_columns


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True)
    parser.add_argument("--input", required=False)
    args = parser.parse_args()

    cfg = load_config(args.config)
    input_path = args.input or cfg["paths"]["raw_dir"]
    input_path = Path(input_path)

    if input_path.is_file():
      df = read_news_file(input_path, sheet_name=cfg["input"].get("sheet_name"))
      out = normalize_columns(df, cfg["schema"])
      print(out.head())
      return

    raise ValueError("Provide a concrete input file for the current scaffold version.")


if __name__ == "__main__":
    main()

