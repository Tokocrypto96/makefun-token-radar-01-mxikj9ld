#!/usr/bin/env python3
"""Token Radar CLI

A simple command‑line tool that shows upcoming cryptocurrency token launches.
It uses a built‑in sample dataset and can also read a CSV file supplied by the
user.

Usage:
  python3 main.py [--file PATH]

Options:
  --file PATH   Path to a CSV file with columns: name,symbol,launch_date (ISO 8601).
                If omitted, the built‑in sample data is used.
"""

import argparse
import csv
import datetime
import sys
from pathlib import Path
from typing import List, Dict

SampleData = [
    {"name": "Example Token A", "symbol": "ETA", "launch_date": "2024-12-15"},
    {"name": "Future Coin", "symbol": "FUT", "launch_date": "2025-01-10"},
    {"name": "NextGen Token", "symbol": "NGT", "launch_date": "2024-11-30"},
]


def parse_date(date_str: str) -> datetime.date:
    """Parse an ISO‑8601 date string to a :class:`datetime.date`.

    Raises ``ValueError`` if the format is invalid.
    """
    return datetime.datetime.strptime(date_str, "%Y-%m-%d").date()


def load_from_csv(path: Path) -> List[Dict[str, str]]:
    """Load token launch data from a CSV file.

    The CSV must have a header with ``name``, ``symbol`` and ``launch_date``.
    ``launch_date`` must be in ``YYYY-MM-DD`` format.
    """
    launches: List[Dict[str, str]] = []
    with path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        required = {"name", "symbol", "launch_date"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"CSV file {path} missing required columns: {required}")
        for row in reader:
            # Validate date format early
            parse_date(row["launch_date"])  # may raise
            launches.append({
                "name": row["name"].strip(),
                "symbol": row["symbol"].strip(),
                "launch_date": row["launch_date"].strip(),
            })
    return launches


def get_upcoming_launches(data: List[Dict[str, str]]) -> List[Dict[str, str]]:
    """Return launches that are today or in the future, sorted by date."""
    today = datetime.date.today()
    upcoming = []
    for entry in data:
        launch_date = parse_date(entry["launch_date"])
        if launch_date >= today:
            upcoming.append({**entry, "_date": launch_date})
    upcoming.sort(key=lambda x: x["_date"])
    # Remove the helper key before returning
    for e in upcoming:
        e.pop("_date", None)
    return upcoming


def print_launches(launches: List[Dict[str, str]]) -> None:
    if not launches:
        print("No upcoming token launches found.")
        return
    print(f"{'Launch Date':<12}  {'Symbol':<6}  Name")
    print("-" * 40)
    for entry in launches:
        print(f"{entry['launch_date']:<12}  {entry['symbol']:<6}  {entry['name']}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Token launch radar")
    parser.add_argument(
        "--file",
        type=Path,
        help="Path to a CSV file with token launch data (name,symbol,launch_date).",
    )
    args = parser.parse_args()

    try:
        if args.file:
            data = load_from_csv(args.file)
        else:
            data = SampleData
    except Exception as e:
        print(f"Error loading data: {e}", file=sys.stderr)
        sys.exit(1)

    upcoming = get_upcoming_launches(data)
    print_launches(upcoming)


if __name__ == "__main__":
    main()
