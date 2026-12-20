# Assignment 1 - Data Detective

This folder contains the full audit of `orders.csv`: the profile, the cleaning script, the decision log, the data tests, the before-and-after summary and the questions for the shop owner.

## Files

| File | Purpose |
|------|---------|
| `data/raw/orders.csv` | Untouched copy of the supplied file. Read only. |
| `data/processed/orders_clean.csv` | Cleaned output written by the script. |
| `clean_orders.py` | Reads the raw file, repairs the recorded problems and writes the processed file. |
| `test_orders.py` | 13 data tests with `assert`, including category and range checks. |
| `decision_log.md` | 14 recorded decisions with problem, evidence, decision and reason. |
| `questions_for_owner.md` | The questions that the file alone cannot answer. |
| `assignment1_data_detective.ipynb` | End-to-end notebook with the profile, summary and test output. |

## How to run

From this folder:

```bash
python clean_orders.py
python test_orders.py
```

To rerun and check the notebook outputs:

```bash
jupyter nbconvert --to notebook --execute assignment1_data_detective.ipynb --inplace
```

## Raw data protection

The raw file has SHA-256:

```text
290cb893a8e6556deb75dcf43a122e4b1051101eb6f5816cb55953b3f895c367
```

`test_orders.py` checks this hash before it checks the cleaned data. `clean_orders.py` opens the raw file for reading only and writes only to `data/processed/orders_clean.csv`.

## Result at a glance

- Rows before: 200. Rows after: 200. Rows deleted: 0.
- Missing values after cleaning: quantity 3, unit_price 3, order_date 5, status 1. Notes remain blank in 155 rows because the field is optional.
- Columns dropped: `customer_ref` (an exact copy of `customer_id`).
- Flags added: 9, covering the short row, the long row, 26 standardised city values, 2 missing quantities, 1 malformed quantity, 3 missing prices, 5 missing dates, 1 missing status and 4 same-customer-same-day orders.
- Tests: 13 of 13 pass on the cleaned file.

## Requirements

Python 3 with `pandas`, `matplotlib`, `nbformat` and `nbconvert`.
