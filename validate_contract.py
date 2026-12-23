"""Local validation harness for the proposed Swynex practice API contract.
This is not a deployed HTTP server; it validates request bodies and record lookup rules.
"""
import json

FIELDS = {"sku", "name", "quantity", "reorder_level", "role"}
STRING_FIELDS = {"sku", "name", "role"}
NUMBER_FIELDS = {"quantity", "reorder_level"}

def validate_body(body, method):
    if not isinstance(body, dict):
        return 400, "Request body must be a JSON object"
    if method == "POST":
        missing = FIELDS - set(body)
        unknown = set(body) - FIELDS
        if missing:
            return 422, "Missing required fields: " + ", ".join(sorted(missing))
        if unknown:
            return 422, "Unknown fields: " + ", ".join(sorted(unknown))
    elif method == "PATCH":
        if not body:
            return 400, "PATCH body must contain at least one field"
        unknown = set(body) - FIELDS
        if "record_id" in body:
            return 422, "record_id is immutable"
        if unknown:
            return 422, "Unknown fields: " + ", ".join(sorted(unknown))
    else:
        return 400, "Unsupported validation method"

    for field in STRING_FIELDS & set(body):
        value = body[field]
        if not isinstance(value, str) or not value.strip():
            return 422, field + " must be a non-empty string"

    for field in NUMBER_FIELDS & set(body):
        value = body[field]
        if isinstance(value, bool) or not isinstance(value, int) or value < 0:
            return 422, field + " must be a non-negative integer"

    return (201, "Valid POST body") if method == "POST" else (200, "Valid PATCH body")

def run_tests():
    tests = [
        ("T01", "Normal POST input", "POST", {
            "sku": "SKU-009", "name": "Sample D", "quantity": 15,
            "reorder_level": 5, "role": "owner"
        }, 201),
        ("T02", "Missing required fields", "POST", {
            "sku": "SKU-010", "name": "Sample E"
        }, 422),
        ("T03", "Negative quantity", "POST", {
            "sku": "SKU-011", "name": "Sample F", "quantity": -5,
            "reorder_level": 3, "role": "owner"
        }, 422),
    ]
    results = []
    for test_id, label, method, body, expected in tests:
        observed, message = validate_body(body, method)
        results.append({
            "test_id": test_id, "test_case": label,
            "expected": expected, "observed": observed,
            "pass_fail": "PASS" if observed == expected else "FAIL",
            "evidence": message
        })
    return results

if __name__ == "__main__":
    print(json.dumps(run_tests(), indent=2))
