"""Check an incoming CSV against the header row of a reference CSV."""
import argparse
import csv
import json
from collections import Counter


def read_header(path):
    with open(path, newline="", encoding="utf-8-sig") as source:
        header = next(csv.reader(source, strict=True), [])
    if not header or any(not field.strip() for field in header):
        raise ValueError(f"{path}: missing or blank column name")
    return header


def compare(expected, actual, ordered=False):
    if len(set(expected)) != len(expected):
        raise ValueError("Reference has duplicate column names")
    required, found = set(expected), set(actual)
    missing = sorted(required - found)
    extra = sorted(found - required)
    duplicates = sorted(k for k, count in Counter(actual).items() if count > 1)
    reordered = ordered and not (extra or missing or duplicates) and actual != expected
    return dict(matches=not any((missing, extra, duplicates, reordered)),
                missing=missing, extra=extra, duplicates=duplicates, reordered=bool(reordered))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reference")
    parser.add_argument("incoming")
    parser.add_argument("--ordered", action="store_true")
    args = parser.parse_args()
    try:
        result = compare(read_header(args.reference), read_header(args.incoming), args.ordered)
    except (OSError, ValueError, csv.Error) as error:
        parser.exit(2, f"Cannot check headers: {error}\n")
    print(json.dumps(result))
    raise SystemExit(0 if result["matches"] else 1)
