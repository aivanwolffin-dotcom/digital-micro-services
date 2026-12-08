#!/usr/bin/env python3
"""Clean a CSV: trim whitespace, remove fully empty rows and duplicate rows.

Usage:
    python csv-cleaner.py sample-input.csv cleaned-output.csv
Uses only Python's standard library.
"""
import argparse
import csv


def clean_csv(source: str, destination: str) -> tuple[int, int]:
    with open(source, "r", newline="", encoding="utf-8-sig") as src:
        reader = csv.DictReader(src)
        if not reader.fieldnames:
            raise ValueError("The input CSV must contain a header row.")
        headers = [name.strip() for name in reader.fieldnames]
        rows = []
        seen = set()
        for raw in reader:
            row = {
                (key or "").strip(): (value or "").strip()
                for key, value in raw.items()
                if key is not None
            }
            if not any(row.values()):
                continue
            signature = tuple(row.get(header, "") for header in headers)
            if signature in seen:
                continue
            seen.add(signature)
            rows.append(row)

    with open(destination, "w", newline="", encoding="utf-8") as dst:
        writer = csv.DictWriter(dst, fieldnames=headers, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    return len(rows), len(seen)


def main() -> None:
    parser = argparse.ArgumentParser(description="Clean whitespace, blank rows and duplicates in a CSV.")
    parser.add_argument("input", help="Source CSV file")
    parser.add_argument("output", help="Destination CSV file")
    args = parser.parse_args()
    kept, unique = clean_csv(args.input, args.output)
    print(f"Done: {kept} data rows written to {args.output}.")


if __name__ == "__main__":
    main()
