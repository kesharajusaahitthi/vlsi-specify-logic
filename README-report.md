# Task 1 — Specify Logic

## Purpose
This practice submission documents a simple digital-controller output rule using synthetic practice data.

## Logic specification
- `reset` is assumed **active-high** and synchronous/combinationally represented in this truth-table exercise: when `reset = 1`, output is `0`.
- When `reset = 0`, output is `1` only when `enable = 1`, `input_a = 1`, and `input_b = 1`.
- Otherwise, output is `0`.
- Boolean form: `output = ~reset & enable & input_a & input_b`.

## Files
- `truth_table.csv` — input combinations and expected output.
- `validation-results.csv` — three sample checks with expected and observed values.
- `validation-log.txt` — readable validation summary.
- `validate_logic.py` — small script to check the truth-table values against the rule.
- `workflow.txt` — reproducible workflow and assumptions.

## How to validate
Run from this folder with Python 3:
```bash
python validate_logic.py
```
A successful run prints `Summary: PASS; failures=0`.

## Validation evidence
The CSV and text log document three software-level cases: reset active, normal enabled operation with both inputs high, and disabled operation. Expected and observed values match in each case.

## Limitations
This is a logic-specification exercise using synthetic practice data. It is not a synthesis result, FPGA test, silicon test, or physical-hardware validation. Clock behavior is not modeled because this truth-table specification is combinational. If the internship brief defines a different reset polarity or clocked behavior, update the assumptions and rerun validation.
