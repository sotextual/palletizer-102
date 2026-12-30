"""Validate structural relationships in the recorded evidence."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

import csv
with (ROOT / "tests/results.csv").open(newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
keys = [(row["test"], int(row["seed"])) for row in rows]
if len(keys) != len(set(keys)):
    raise SystemExit("duplicate scenario/seed pair")
from collections import Counter
counts = Counter(row["test"] for row in rows)
if len(counts) != 3 or set(counts.values()) != {50}:
    raise SystemExit("expected 50 recorded trials per scenario")
print(f"{len(keys)} distinct scenario/seed pairs across {len(counts)} scenarios")
