# Swynex Backend Internship — Task 01

## Deliverables
- `API-contract.md` — proposed GET, POST and PATCH API contract.
- `working-inventory.csv` — separate working copy of the supplied 24-row practice data, with an added `record_id`.
- `validate_contract.py` — local validation harness for the proposed POST/PATCH request-body rules.
- `validation-results.csv` — expected vs observed status codes for three test cases.
- `validation-evidence.txt` — readable output from the local test run.

## Tools
Python 3 and pandas were used to create the working CSV. The validation harness itself uses only Python's standard library.

## Reproduction
1. Keep the original supplied `practice-data.csv` unchanged.
2. Run `python validate_contract.py`.
3. Compare the printed results with `validation-results.csv`.
4. Review `API-contract.md` for endpoint definitions and assumptions.

## Input and workflow
The original practice data has 24 rows and five fields: `sku`, `name`, `quantity`, `reorder_level`, and `role`. The working copy preserves all five fields and all rows, adding a generated `record_id` as a separate identifier.

## Assumptions and limitations
- `record_id` is an explicit design addition because the supplied data contains repeated SKU values.
- SKU uniqueness is not enforced because the business rule is not specified and repeated SKUs occur in the input.
- `quantity` and `reorder_level` are assumed to be non-negative integers.
- `sku`, `name`, and `role` are assumed to be non-empty strings.
- The meaning of `role` and role-based permissions are not defined by the supplied data dictionary.
- The validation harness tests documented request-body rules locally. It is not a running HTTP API and does not prove network behavior, database persistence, authentication, or deployment.

## Original-to-output workflow
`practice-data.csv` (original, unchanged) -> read as text/numeric columns -> add sequential `record_id` in a separate working copy -> `working-inventory.csv` -> define routes and rules in `API-contract.md` -> run local validation cases -> record actual results in `validation-results.csv` and `validation-evidence.txt`.

## Safety
All records are fictional practice data. No credentials, personal information, real customer data, production systems, or real accounts are used.
