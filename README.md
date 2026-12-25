# Digital Controller – SWYNEX VLSI Design Internship

## 1. Project Overview

This project is part of the SWYNEX VLSI Design Internship – Task 01: Specify Logic.

The objective is to define and verify a simple digital controller using the supplied synthetic practice dataset.

## 2. Input Signals

| Signal | Description |
|---|---|
| reset | Reset input |
| enable | Controller enable |
| input_a | First data input |
| input_b | Second data input |
| expected_output | Expected output |

## 3. Logic Specification

The output is HIGH only when reset is LOW, enable is HIGH, and both inputs are HIGH.

**Boolean expression:**

`Y = ~reset & enable & input_a & input_b`

## 4. Truth Table

| Reset | Enable | A | B | Y |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 0 | 1 | 0 |
| 0 | 0 | 1 | 0 | 0 |
| 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 0 |
| 0 | 1 | 1 | 0 | 0 |
| 0 | 1 | 1 | 1 | 1 |
| 1 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 | 0 |
| 1 | 0 | 1 | 0 | 0 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 |
| 1 | 1 | 1 | 1 | 0 |

## 5. Clock and Reset Assumptions

- Reset is active HIGH.
- Reset forces output LOW.
- Reset has priority over enable.
- The supplied dataset does not specify a clock signal.
- Clocked or sequential behavior is not experimentally validated.

## 6. Validation and Testing

The digital controller was validated using a Python script (`validate_controller.py`).

Three validation categories were covered:

1. Normal input cases using all 16 supplied dataset records.
2. Missing or empty input validation.
3. Constraint violation testing using a non-binary input.

### Validation Summary

| Test Category | Total | Passed | Failed |
|---|---:|---:|---:|
| Original dataset | 16 | 16 | 0 |
| Missing input | 1 | 1 | 0 |
| Invalid input | 1 | 1 | 0 |
| **Total** | **18** | **18** | **0** |

**Overall Result: 18/18 tests passed.**

Detailed test results are available in `validation-results.csv`.

## 7. Tools Used

- GitHub
- CSV datasets
- Python 3.15.3
- Command Prompt

## 8. Limitations

- This is a simulated practice project.
- No physical hardware implementation is included.
- The original dataset contains 16 synthetic records.
- Clock behavior is not specified.
- Sequential behavior has not been validated.

## 9. Conclusion

The digital controller was successfully specified and validated using the supplied practice dataset. Its Boolean logic and truth table were documented, and all 18 validation tests passed using Python simulation.

**Internship:** SWYNEX VLSI Design Internship  
**Task:** 01 – Specify Logic

