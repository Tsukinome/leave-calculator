from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent))
from leave_calculator import leave_balance, parse_date

TABLE = Path(__file__).parent / "test_cases.md"


def rows():
    for line in TABLE.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and cells[0].isdigit():
            yield cells


def main():
    failures = 0
    for number, start, check, carried, taken, expected, *_ in rows():
        try:
            actual = f"{leave_balance(parse_date(start), parse_date(check), float(carried), float(taken)):g}"
        except ValueError as error:
            actual = str(error)
        try:
            passed = float(actual) == float(expected)
        except ValueError:
            passed = actual == expected
        failures += not passed
        print(f"Row {number}: {'PASS' if passed else 'FAIL'} (expected {expected}, got {actual})")
    print(f"{failures} failed" if failures else "All rows passed")


if __name__ == "__main__":
    main()
