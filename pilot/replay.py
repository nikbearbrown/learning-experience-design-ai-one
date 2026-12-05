"""Verify a fictional pilot, with unknown kept separate from failure."""
import csv
from pathlib import Path


def disposition(delivered, equivalent, points):
    if not delivered:
        return "delivery failure", "unknown"
    if not equivalent:
        return "prompt mismatch", "unknown"
    if points not in (0, 1, 2):
        raise ValueError("A comparable final submission needs a rubric score")
    return "scored", "pass" if points == 2 else "not_met"


def main():
    with Path(__file__).with_name("records.csv").open(encoding="utf-8", newline="") as stream:
        records = list(csv.DictReader(stream))
    total = len(records)
    complete = [r for r in records if r["completed"] == "yes"]
    acceptable = [r for r in complete if r["practice_acceptable"] == "yes"]
    assessed = [r for r in records if r["transfer"] in {"pass", "not_met"}]
    passed = [r for r in assessed if r["transfer"] == "pass"]
    unknown = total - len(assessed)
    both = sum(r["transfer"] == "pass" for r in acceptable)
    missed_transfer = sum(r["transfer"] == "not_met" for r in acceptable)
    assert (total, len(complete), len(acceptable), len(assessed), len(passed), unknown) == (6, 5, 4, 5, 2, 1)
    assert (len(passed), len(passed) + unknown) == (2, 3)
    assert (both, missed_transfer) == (1, 3)
    cases = [
        ((False, True, None), ("delivery failure", "unknown")),
        ((True, False, None), ("prompt mismatch", "unknown")),
        ((True, True, 1), ("scored", "not_met")),
        ((True, True, 2), ("scored", "pass")),
    ]
    for inputs, expected in cases:
        assert disposition(*inputs) == expected
    print(f"Complete {len(complete)}/{total}; practice {len(acceptable)}/{len(complete)}")
    print(f"Unaided {len(passed)}/{len(assessed)} assessed; unknown {unknown}")
    print(f"Full cohort bounds {len(passed)}/{total} to {len(passed) + unknown}/{total}")
    print("Seven checks passed.")


if __name__ == "__main__":
    main()
