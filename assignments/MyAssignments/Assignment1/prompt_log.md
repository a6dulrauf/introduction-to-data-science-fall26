# Prompt log

Tools: Colab's Gemini agent wrote the code. I also used Claude to review my findings and to talk through my decisions. I made the decisions listed in `decision_log.md`.

| # | What I asked the agent | What it returned | What I did |
|---|------------------------|------------------|------------|
| 1 | Create the folders, put `orders.csv` in `data/raw/`, and profile it without changing anything. | A profile. It crashed on the ragged lines, so the agent added `on_bad_lines='skip'`. | Kept `skip` for profiling only, because it silently drops line 122. The final script reads with the `csv` module instead. |
| 2 | Print the raw text of lines 41 and 122 and the header. | Line 41 has 7 fields, line 122 has 11 (extra "unexpected"). | Used this as evidence in the log. |
| 3 | Show every empty cell, value counts with spaces visible, min/max of quantity and price, look-alike duplicates, and impossible dates. | Output only. Nothing odd in ranges, dates or duplicates. | Logged "nothing found" as row 12. |
| 4 | Clean the data but don't fix anything yet, just propose. | 5 proposals. It also offered a button to "handle missing values". | Did not use the button, because it could fill values. I answered each proposal myself. |
| 5 | Write the cleaning script with my 5 decisions plus one `row_issue_flag` column. | A script with `errors='coerce'`. | Had `errors='coerce'` removed so bad values can't be hidden. |
| 6 | Remove `errors='coerce'` and keep quantity as an integer. | The script crashed on `N/A` in quantity. The agent's fix also added `'nan'` and `N/A` for unit_price. | Asked it to re-read the raw file as text and list every missing code before changing anything. |
| 7 | Read the raw file as strings and list empty cells and placeholders with order_ids. | `N/A` x2 in quantity, `?` x2 and one blank in unit_price, 5 blank dates. No `nan` anywhere. | Told it to replace only `2o` and `N/A` in quantity and only `?` in unit_price. |
| 8 | Rerun and print row count, missing per column, the order_id of `2o`, and raw line count. | 200 rows, `2o` is order 1054, raw file has 201 lines. | Used as "after" numbers. |
| 9 | Write 8 asserts on the cleaned file. | 8 tests, all passed. | Checked that each one would fail if the cleaning went wrong. |
| 10 | Make a before-and-after table, then count city spellings before and after. | Tables of missing counts and city counts (Karachi 91 to 117). | Used in `summary.md`. |

Things I rejected: dropping `notes` for being 77% blank, filling missing quantities or prices, changing `2o` to 2, and deleting lines 41 and 122.
