from __future__ import annotations

import argparse
import json
import pathlib
from typing import Any, Dict

import pandas as pd


def summarize(csv_path: str) -> Dict[str, Any]:
    """
    Read a CSV and return a small summary:
      - rows, cols
      - NA counts per column
      - numeric means (rounded)
      - adds 'price_per_unit' if 'price' and 'quantity' exist
    """
    p = pathlib.Path(csv_path)
    if not p.exists():
        raise FileNotFoundError(f"CSV not found: {csv_path}")

    df = pd.read_csv(p)

    # Optional derived column
    if "quantity" in df.columns and "price" in df.columns:
        # Avoid divide-by-zero
        df["price_per_unit"] = df["price"] / df["quantity"].replace({0: pd.NA})

    out = {
        "rows": int(len(df)),
        "cols": int(len(df.columns)),
        "na_counts": {k: int(v) for k, v in df.isna().sum().to_dict().items()},
        "numeric_means": {
            k: (None if pd.isna(v) else float(round(v, 3)))
            for k, v in df.select_dtypes("number").mean(numeric_only=True).to_dict().items()
        },
        "columns": list(df.columns),
    }
    return out


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Summarize a CSV (rows/cols/NA counts/numeric means)."
    )
    parser.add_argument(
        "--file",
        "-f",
        default="python/data/sample.csv",
        help="Path to CSV file (default: python/data/sample.csv)",
    )
    parser.add_argument(
        "--out",
        "-o",
        default=None,
        help="Optional path to write JSON summary (e.g., python/data/summary.json)",
    )
    args = parser.parse_args()

    summary = summarize(args.file)
    # Pretty print to console
    print(json.dumps(summary, indent=2))

    # Optionally write to JSON file
    if args.out:
        out_path = pathlib.Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
        print(f"\nSaved summary to: {out_path.resolve()}")


if __name__ == "__main__":
    main()
