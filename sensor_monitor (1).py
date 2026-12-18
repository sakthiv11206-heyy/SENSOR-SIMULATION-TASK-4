import json
import csv
from pathlib import Path

folder = Path(__file__).resolve().parent

def validate_sensor(data):
    if not isinstance(data, dict) or not data:
        return "Missing or empty input detected"

    if "sensor" not in data or "value" not in data:
        return "Missing or empty input detected"

    if data["sensor"] not in ["temperature", "voltage", "current"]:
        return "Invalid value detected"

    value = data["value"]

    if type(value) not in [int, float] or not 0 <= value <= 100:
        return "Invalid value detected"

    return "Valid input accepted"


print("=== Sensor Monitor Simulation ===")

try:
    with open(folder / "mock-input.json", "r") as file:
        data = json.load(file)

    print("Input Data Loaded Successfully")
    print("Simulation Completed")

except Exception as e:
    print("Input Error:", e)


print("\n=== Individual Validation Tests ===")

tests = [
    ("T01", "Normal input",
     {"sensor": "temperature", "value": 25},
     "Valid input accepted"),

    ("T02", "Missing or empty input",
     {},
     "Missing or empty input detected"),

    ("T03", "Constraint violation",
     {"sensor": "temperature", "value": 150},
     "Invalid value detected")
]

results = []

for test_id, name, input_data, expected in tests:

    observed = validate_sensor(input_data)

    status = "PASS" if observed == expected else "FAIL"

    print(f"\nTest ID: {test_id}")
    print(f"Test Case: {name}")
    print(f"Expected: {expected}")
    print(f"Observed: {observed}")
    print(f"Result: {status}")

    results.append([
        test_id,
        name,
        expected,
        observed,
        status,
        "validation-tests.png"
    ])

with open(folder / "validation-results.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])
    writer.writerows(results)

print("\nValidation Results Saved Successfully")
