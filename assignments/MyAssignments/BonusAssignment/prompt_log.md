# Prompt log: The Statistical Story

**AI tools used:** Gemini in Google Colab wrote the first version of the code. Claude checked the numbers against the CSV, and helped draft the final notebook. I read the results and checked that the numbers match the data.

## Summary of prompts

| # | What I asked Gemini to do | Rules I gave |
|---|---|---|
| 1 | Load `exam_scores.csv` show shape, dtypes, first 5 rows, missing values, duplicate IDs. Make a table of mean, median, SD, Q1, Q3, IQR for the 5 numeric columns and add skew. | Do not change any data; no conclusions yet and round to 2 decimals. |
| 2 | Find outliers with the IQR rule in `commute_minutes` and `final_score`: print the fences, then every row outside them with the count. | Do not delete or fix anything and do not explain the outliers. |
| 3 | Compare sections A, B and C on `final_score`: table of count, median, IQR, SD and mean. Create one box plot with every student's point so the spread is visible. | Add neutral chart title for now. No conclusions and reply with one sentence only. |
| 4 | Scatter plot of study hours vs final score. Pearson and Spearman correlations. Correlation of attendance with study hours and with final score. correlation of study hours vs final score inside three attendance bands (under 75, 75 to 89, 90 and above). | No trend line, neutral title, no conclusions and reply with one sentence only. |
| 5 | Histogram of `commute_minutes` with mean and median lines. Study hours vs final score as three side-by-side panels, one per attendance band, with the same axis limits. | Neutral titles, no conclusions, and reply with one sentence only. |

## How I verified
- After each step I recomputed the same numbers directly from `exam_scores.csv` in a separate check. Everything matched: shape, summary table, fences, outlier counts, section table, correlations and attendance-band table.
- The final notebook has a "Check my numbers" cell with `assert` statements for the key results.
- I did not keep Gemini's written summaries. Some claims were not supported by the data (for example "symmetrical distributions", and calling the study-hours outliers "high-achieving").

## What I changed or added after the prompts
- Replaced the neutral chart titles with titles that state each finding.
- Wrote the outlier classification (real but extreme, error, or unknown), the chart questions and explanations, and the one-page story.
