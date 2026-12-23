# API Contract — Simulated Inventory API

**Internship:** Swynex Technology — Backend Development  
**Task:** 01 — Specify endpoints  
**Status:** Proposed contract for a fictional practice project

## 1. Purpose and scope

This contract defines GET, POST and PATCH endpoints for the supplied fictional inventory data. It is an API design and validation exercise, not a production deployment.

Base path: `/api/inventory`  
Request/response format: JSON (`Content-Type: application/json`)

## 2. Source fields

The supplied `practice-data.csv` contains 24 records and these five fields:

| Field | Type | Meaning |
|---|---|---|
| `sku` | string | Synthetic identifier; preserve as text |
| `name` | string | Fictional name |
| `quantity` | integer | Fictional quantity |
| `reorder_level` | integer | Fictional reorder threshold |
| `role` | string | Fictional role value; permissions are not defined |

The source contains repeated SKU values and differing values across rows. Therefore this contract does **not** assume that SKU uniquely identifies a row.

### Explicit design assumptions

1. The API assigns a server-generated positive integer `record_id` to each inventory record. This field is not in the source CSV.
2. All 24 source rows are retained in their original order; no duplicate rows are merged or deleted.
3. `quantity` and `reorder_level` are non-negative integers.
4. `sku`, `name` and `role` are non-empty strings after trimming whitespace.
5. `role` is stored as supplied. No authorization or role permissions are inferred.
6. The business owner must clarify whether SKU should be unique and what each role is allowed to do before production use.
7. No authentication, persistence technology, pagination, concurrency handling or production deployment is specified in this exercise.

## 3. Endpoint summary

| Method | Path | Purpose | Success |
|---|---|---|---|
| GET | `/api/inventory` | List all records | 200 OK |
| GET | `/api/inventory/{record_id}` | Retrieve one record | 200 OK |
| POST | `/api/inventory` | Create a record | 201 Created |
| PATCH | `/api/inventory/{record_id}` | Partially update a record | 200 OK |

## 4. Common response format

Success:
```json
{
  "success": true,
  "data": {}
}
```

Error:
```json
{
  "success": false,
  "message": "Human-readable explanation"
}
```

## 5. Endpoint details

### 5.1 List inventory

`GET /api/inventory`

Returns all records in the current dataset.

Example response (abbreviated):
```json
{
  "success": true,
  "count": 24,
  "data": [
    {
      "record_id": 1,
      "sku": "SKU-001",
      "name": "Sample B",
      "quantity": 9,
      "reorder_level": 6,
      "role": "owner"
    }
  ]
}
```

Status: `200 OK`.

### 5.2 Get one inventory record

`GET /api/inventory/{record_id}`

Path parameter: `record_id` — positive integer assigned by the API.

Example: `GET /api/inventory/1`

Returns the matching record.

- `200 OK` — record found.
- `400 Bad Request` — record_id is not a valid positive integer.
- `404 Not Found` — no record has that ID.

### 5.3 Create inventory record

`POST /api/inventory`

Required JSON body:
```json
{
  "sku": "SKU-009",
  "name": "Sample D",
  "quantity": 15,
  "reorder_level": 5,
  "role": "owner"
}
```

The server assigns the next available `record_id`; clients must not supply it.

- `201 Created` — record created.
- `400 Bad Request` — malformed JSON or request body is not an object.
- `415 Unsupported Media Type` — request is not sent as JSON.
- `422 Unprocessable Content` — required field missing, wrong type, empty string, negative quantity/reorder_level, or unexpected field.

SKU uniqueness is deliberately not enforced in this practice contract because the supplied source contains repeated SKUs and the business rule is unspecified. Confirm this rule before production use.

### 5.4 Partially update inventory record

`PATCH /api/inventory/{record_id}`

The body contains one or more fields to change. Only supplied fields are changed; omitted fields remain unchanged.

Example:
```json
{
  "quantity": 20
}
```

Allowed fields: `sku`, `name`, `quantity`, `reorder_level`, `role`.

- `200 OK` — update successful; return the updated record.
- `400 Bad Request` — malformed JSON, invalid record_id, or empty patch body.
- `404 Not Found` — record_id does not exist.
- `415 Unsupported Media Type` — request is not JSON.
- `422 Unprocessable Content` — unknown/immutable field, wrong type, empty string, or negative numeric value.

`record_id` cannot be changed by PATCH.

## 6. Validation rules

| Field | Required on POST | PATCH behavior | Rule |
|---|---:|---|---|
| sku | Yes | Optional | Non-empty string |
| name | Yes | Optional | Non-empty string |
| quantity | Yes | Optional | Integer >= 0; booleans are not accepted as integers |
| reorder_level | Yes | Optional | Integer >= 0; booleans are not accepted as integers |
| role | Yes | Optional | Non-empty string |
| record_id | No | Not allowed | Server-generated immutable identifier |

Unknown fields are rejected. PATCH requires at least one allowed field. Missing values are not silently defaulted.

## 7. Response code summary

| Code | Meaning | Use |
|---|---|---|
| 200 | OK | Successful GET or PATCH |
| 201 | Created | Successful POST |
| 400 | Bad Request | Malformed JSON, invalid path ID, empty PATCH |
| 404 | Not Found | Record ID does not exist |
| 415 | Unsupported Media Type | Non-JSON request |
| 422 | Unprocessable Content | Field validation failure |
| 500 | Internal Server Error | Unexpected server failure |

## 8. Limitations / questions for business clarification

- Repeated SKUs exist in the supplied file. Confirm whether SKU uniqueness is required.
- `role` values exist, but the source does not define permissions or authentication.
- The source does not specify database choice, persistence, pagination, audit history or concurrency behavior.
- The contract uses an assumed generated `record_id` to distinguish repeated SKU rows.
- This contract is a design artifact; the included validation harness checks the documented rules locally and is not a deployed HTTP server.
