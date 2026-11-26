#!/usr/bin/env python3
"""Convert Chinese hospital SI lab values to US conventional units (and reverse)."""
import argparse
import json
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent / "biomarkers.json"


def load_table() -> dict:
    items = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return {item["key"]: item for item in items}


def main() -> int:
    table = load_table()
    parser = argparse.ArgumentParser(
        description="Convert laboratory biomarkers between Chinese hospital SI units and US conventional units."
    )
    parser.add_argument("biomarker", nargs="?", help="Biomarker key (use --list to inspect keys)")
    parser.add_argument("value", nargs="?", type=float, help="Numeric laboratory value")
    parser.add_argument("--to-si", action="store_true", help="Convert from US conventional unit to SI unit")
    parser.add_argument("--list", action="store_true", help="List supported biomarkers")
    args = parser.parse_args()

    if args.list or not args.biomarker:
        print(f"{'Key':<20} {'Biomarker':<28} {'SI':<10} {'US':<10}")
        print("-" * 72)
        for k, v in table.items():
            print(f"{k:<20} {v['name']:<28} {v['si_unit']:<10} {v['us_unit']:<10}")
        return 0

    key = args.biomarker.strip().lower()
    if key not in table:
        parser.error(f"Unknown biomarker '{key}'. Run with --list to see valid keys.")
    if args.value is None:
        parser.error("Please provide a numeric value to convert.")

    b = table[key]
    factor = b["si_to_us_factor"]
    if args.to_si:
        out = args.value / factor
        print(f"{b['name']}: {args.value} {b['us_unit']} = {out:.2f} {b['si_unit']}")
    else:
        out = args.value * factor
        print(f"{b['name']}: {args.value} {b['si_unit']} = {out:.2f} {b['us_unit']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
