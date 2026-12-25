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

Boolean expression:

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

## 6. Validation Plan

Three required validation categories:

1. Normal input case.
2. Missing or empty input case.
3. Constraint violation case.

Expected and observed results will be recorded in validation-results.csv after testing.

## 7. Tools Used

- GitHub
- CSV datasets
- Python for validation

## 8. Limitations

- This is a simulated practice project.
- No physical hardware implementation is included.
- The original dataset contains 16 synthetic records.
- Clock behavior is not specified.

## 9. Conclusion

The project defines a digital controller using reset, enable, and two input signals. Its logic is represented through a truth table and will be evaluated using validation cases.

**Internship:** SWYNEX VLSI Design Internship  
**Task:** 01 – Specify Logic


