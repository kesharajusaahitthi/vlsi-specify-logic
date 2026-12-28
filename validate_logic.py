#!/usr/bin/env python3
"""Validate the practice truth table against the specified controller rule."""
import csv
import sys

def expected(reset, enable, input_a, input_b):
    # Assumption: reset is active-high and forces output low.
    return 0 if int(reset) == 1 else int(bool(int(enable) and int(input_a) and int(input_b)))

def main(path="truth_table.csv"):
    failures = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            want = expected(row["reset"], row["enable"], row["input_a"], row["input_b"])
            got = int(row["expected_output"])
            status = "PASS" if want == got else "FAIL"
            print(f'{row["case_id"]}: {status} (expected_output={got}, rule_output={want})')
            failures += status == "FAIL"
    print(f"Summary: {'FAIL' if failures else 'PASS'}; failures={failures}")
    return 1 if failures else 0

if __name__ == "__main__":
    sys.exit(main())
