# Assignment 1: Data Detective

Cleaning `orders.csv` (200 orders) for the shop owner's next report.

## How to run

1. Open the notebook (`Assignment1.ipynb`) in Google Colab.
2. Make sure data/raw/orders.csv exists. If not then first create 'data/raw/' and 'data/processed/' folders and upload 'orders.csv' into data/raw/ folder.
2. Runtime > Restart session and run all.
3. The cleaned file is written to `data/processed/orders_clean.csv`. The last cell runs the tests and prints `all tests passed`.

## Files

- `data/raw/orders.csv`: It is the original file which was never changed.
- `data/processed/orders_clean.csv`: Cleaned file made by the notebook
- `decision_log.md`: every problem, the evidence, my decision and the reason
- `summary.md`: profile, and before-and-after numbers
- `questions_for_owner.md`: what I could not decide from the file
- `prompt_log.md`: how I used the AI agent

## Tests (all run on the cleaned file)

1. 200 rows are still there, so no row was lost.
2. `order_id` has no duplicates.
3. Quantity is between 1 and 4 where it is not missing (range check).
4. Unit price is above 0 where it is not missing (range check).
5. City is only Karachi, Lahore or Islamabad, so KHI and karachi are gone (category check).
6. Category is only Fashion, Home, Electronics or Grocery (category check).
7. `customer_ref` is no longer a column.
8. Exactly 2 rows have `row_issue_flag` = 1.

## Known limits

- The script fixes lines 41 and 122 by line number. That works for this file only, because the profile showed these two lines.
- I assumed KHI means Karachi. It is in my questions for the owner.
