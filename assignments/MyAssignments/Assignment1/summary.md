# Summary: profile, and before and after

## Profile (before changing anything)

200 orders, 10 columns. Dates are all written as YYYY-MM-DD. Pandas could read only 199 rows at first, because line 122 has an extra field.

| Problem | Quality dimension | Where |
|---------|-------------------|-------|
| Line 41 has 7 fields, line 122 has 11 | Validity (and completeness for line 41) | orders 1040, 1121 |
| `'2o'` in quantity | Validity | order 1054 |
| `N/A` in quantity | Completeness (a second missing code) | orders 1031, 1088 |
| `?` in unit_price | Validity | orders 1023, 1140 |
| Blank unit_price | Completeness | order 1077 |
| Blank order_date | Completeness | 5 orders |
| City written as Karachi, karachi, KHI | Consistency | 91, 10, 16 orders |
| `customer_ref` same as `customer_id` | Uniqueness (redundancy) | all rows |
| `status` is always "completed" | No new information | 199 of 200 rows |
| `notes` mostly blank | Completeness | 156 of 200 rows |

Accuracy and timeliness: nothing found, and accuracy can't be fully checked from the file alone.

## Before and after

| | Before | After |
|---|---|---|
| Rows | 200 | 200 |
| Columns | 10 | 10 |
| Flag columns added | none | `row_issue_flag` (1 for lines 41 and 122) |
| Column dropped | none | `customer_ref` |

Missing values per column:

| Column | Before: empty | Before: `N/A` | Before: `?` | Before: `2o` | After: missing |
|--------|---|---|---|---|---|
| order_id | 0 | 0 | 0 | 0 | 0 |
| customer_id | 0 | 0 | 0 | 0 | 0 |
| customer_ref | 0 | 0 | 0 | 0 | dropped |
| city | 0 | 0 | 0 | 0 | 0 |
| category | 0 | 0 | 0 | 0 | 0 |
| quantity | 0 | 2 | 0 | 1 | 3 |
| unit_price | 1 | 0 | 2 | 0 | 3 |
| order_date | 5 | 0 | 0 | 0 | 5 |
| status | 1 | 0 | 0 | 0 | 1 |
| notes | 156 | 0 | 0 | 0 | 156 |

City counts:

| City | Before | After |
|------|--------|-------|
| Karachi | 91 | 117 |
| karachi | 10 | 0 |
| KHI | 16 | 0 |
| Lahore | 51 | 51 |
| Islamabad | 32 | 32 |

No rows were deleted. Nothing was filled in or guessed.
