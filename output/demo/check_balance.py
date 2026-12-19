"""Verify the recorded PR #399 trace. Does not launch the plugin."""
import csv
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
import sys


def check_trace(rows):
    if len(rows) != 14:
        raise ValueError(f"Expected the initial state plus 13 events, got {len(rows)} rows")
    expected = Decimal("0.00")
    for i, row in enumerate(rows):
        step = [Fraction(0), Fraction(1), Fraction(-1, 6)][min(i, 2)]
        if int(row["event"]) != i or Fraction(row["notches"]) != step:
            raise ValueError(f"Wrong event order or input at {i}")
        expected += Decimal("0.24") * step.numerator / step.denominator
        if Decimal(row["main_dB"]) != 0:
            raise ValueError(f"Original trace changed at event {i}")
        if Decimal(row["patch_dB"]) != expected:
            raise ValueError(f"Event {i}: expected {expected} dB, got {row['patch_dB']}")
    return expected


if __name__ == "__main__":
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("values.csv")
    with path.open(encoding="utf-8", newline="") as stream:
        trace = list(csv.DictReader(stream))
    final = check_trace(trace)
    print(f"PASS: 13 inputs. Original stays at zero. Patch crosses zero at event 7 and ends at {final} dB.")
