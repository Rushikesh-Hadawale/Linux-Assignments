"""Compute the arithmetic mean and median of a named CSV column."""
import argparse
import csv
import math
from pathlib import Path
from statistics import mean, median

def read_values(path: Path, column: str) -> list[float]:
    """Read finite numeric values and identify invalid rows by line number."""
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if column not in (reader.fieldnames or []):
            raise ValueError(f"Unknown column: {column}")
        values = []
        for row in reader:
            try:
                value = float(row[column])
                if not math.isfinite(value):
                    raise ValueError("non-finite number")
            except (TypeError, ValueError) as error:
                raise ValueError(f"Invalid {column} on line {reader.line_num}") from error
            values.append(value)
    if not values:
        raise ValueError("Column contains no data")
    return values

def summarize(path: Path, column: str) -> tuple[float, float]:
    """Return (arithmetic mean, median) for the requested column."""
    values = read_values(path, column)
    return mean(values), median(values)

def main() -> None:
    """Parse a file and column, then print both statistics."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("column")
    args = parser.parse_args()
    try:
        average, midpoint = summarize(args.file, args.column)
    except (ValueError, OSError) as error:
        parser.exit(1, f"{error}\n")
    print(f"Mean: {average:g} | Median: {midpoint:g}")

if __name__ == "__main__":
    main()
