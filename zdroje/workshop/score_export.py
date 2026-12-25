"""Grade recorded observations on synthetic export cases, with no model or network."""
import argparse
import json
from itertools import zip_longest
from pathlib import Path


def compare(expected: bytes, downloaded: bytes) -> dict[str, int | str | None]:
    offset = next(
        (i for i, (a, b) in enumerate(zip_longest(expected, downloaded)) if a != b),
        None,
    )
    return {"verdict": "ok" if offset is None else "mismatch", "first_difference": offset}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("answer", type=Path)
    parser.add_argument("--cases", type=Path, default=Path(__file__).with_name("cases.json"))
    args = parser.parse_args()
    cases = json.loads(args.cases.read_text(encoding="utf-8"))
    answers = json.loads(args.answer.read_text(encoding="utf-8"))
    if not isinstance(answers, dict):
        parser.error("answers must be an object keyed by case ID")
    correct = 0
    for case in cases:
        key = case["id"]
        want = compare(bytes.fromhex(case["expected_hex"]), bytes.fromhex(case["download_hex"]))
        got = answers.get(key)
        offset = got.get("first_difference") if isinstance(got, dict) else None
        passed = got == want and (offset is None or type(offset) is int)
        correct += passed
        print(f"{key}: {'PASS' if passed else 'FAIL'}, expected {want}")
    print(f"{correct}/{len(cases)}")
    return int(correct != len(cases))


if __name__ == "__main__":
    raise SystemExit(main())
