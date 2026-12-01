import csv
import pytest
from pathlib import Path

CSV_FILE = Path(__file__).parent / "test_data" / "result.csv"
with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    print(reader.fieldnames)