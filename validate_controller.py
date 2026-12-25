
import csv

INPUT_FILE = "practice-data.csv"
OUTPUT_FILE = "validation-results.csv"

def digital_controller(reset, enable, input_a, input_b):
    values = [reset, enable, input_a, input_b]

    if any(value not in ("0", "1") for value in values):
        raise ValueError("Invalid or missing binary input")

    return int(
        reset == "0"
        and enable == "1"
        and input_a == "1"
        and input_b == "1"
    )


results = []

# Test all 16 original dataset records
with open(INPUT_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        expected = row["expected_output"]

        try:
            observed = str(digital_controller(
                row["reset"],
                row["enable"],
                row["input_a"],
                row["input_b"]
            ))

            status = "PASS" if observed == expected else "FAIL"

        except ValueError as error:
            observed = str(error)
            status = "FAIL"

        results.append([
            row["case_id"],
            "Original dataset test",
            expected,
            observed,
            status,
            "Python simulation"
        ])

# Synthetic test: missing input
try:
    digital_controller("0", "1", "", "1")
    observed = "Unexpected acceptance"
    status = "FAIL"
except ValueError:
    observed = "Rejected missing input"
    status = "PASS"

results.append([
    "MISSING01",
    "Missing input test",
    "REJECTED",
    observed,
    status,
    "Synthetic test"
])

# Synthetic test: invalid input
try:
    digital_controller("0", "1", "2", "1")
    observed = "Unexpected acceptance"
    status = "FAIL"
except ValueError:
    observed = "Rejected invalid input"
    status = "PASS"

results.append([
    "INVALID01",
    "Non-binary input test",
    "REJECTED",
    observed,
    status,
    "Synthetic test"
])

# Save validation results
with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])

    writer.writerows(results)

# Display summary
passed = sum(row[4] == "PASS" for row in results)
failed = sum(row[4] == "FAIL" for row in results)

print("DIGITAL CONTROLLER VALIDATION")
print("-----------------------------")
print("Total tests:", len(results))
print("Passed:", passed)
print("Failed:", failed)
print("Results saved to:", OUTPUT_FILE)
