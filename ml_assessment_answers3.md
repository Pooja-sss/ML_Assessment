# ML Assessment - Question 3

## Question

Design a simple schema for:

- User inputs
- Predictions

Just show tables and fields, no long explanation.

## Answer

### Table: `user_inputs`

| Field | Type |
|---|---|
| `id` | UUID / BIGINT |
| `user_id` | UUID / BIGINT |
| `project_id` | UUID / BIGINT |
| `input_type` | VARCHAR |
| `input_text` | TEXT |
| `input_vector` | JSON / VECTOR / NULL |
| `source` | VARCHAR |
| `created_at` | TIMESTAMP |

### Table: `predictions`

| Field | Type |
|---|---|
| `id` | UUID / BIGINT |
| `input_id` | UUID / BIGINT |
| `model_name` | VARCHAR |
| `model_version` | VARCHAR |
| `prediction_label` | VARCHAR |
| `prediction_score` | FLOAT |
| `output_json` | JSON |
| `latency_ms` | INT |
| `status` | VARCHAR |
| `created_at` | TIMESTAMP |
