# Bonus Assignment - The Statistical Story

This folder contains the statistical analysis of `exam_scores.csv` and the one-page story for the head of department.

## Files

| File | Purpose |
|------|---------|
| `exam_scores.csv` | The supplied data. |
| `bonus_statistical_story.ipynb` | Executed notebook with the full analysis, code and four charts. |
| `statistical_story.md` | The one-page written story and explanations. |
| `figures/` | The four charts saved as PNG files. |

## How to run

```bash
jupyter nbconvert --to notebook --execute bonus_statistical_story.ipynb --inplace
```

The notebook is self-contained. It uses `pandas`, `numpy` and `matplotlib`; it does not need `scipy`.

## Headline findings

- **Sections:** all three have 120 students. Median finals are 51.0 (IQR 13.25), 50.5 (16.25) and 53.0 (20.50) for A, B and C. The medians overlap, but Section C is much more spread out and has 17 students at 70+ versus 6 and 4.
- **Study time:** Pearson *r* = 0.371 (95% CI 0.278 to 0.457), *R²* = 0.137, slope +0.75 marks per hour (95% CI 0.45 to 1.07). The association is moderate and survives the extreme cases.
- **Attendance:** correlates 0.320 with finals and 0.240 with study hours. The partial correlation between study and finals, controlling for attendance, is 0.320, so attendance explains only a small part.
- **Causation:** none of this proves that studying more causes higher marks. The file is observational and self-reported, and the key confounders are missing.

## Charts

1. `fig1_commute_outliers.png` - commute is right-skewed and has 15 flagged values.
2. `fig2_section_spread.png` - Section C has the widest spread and longest top tail.
3. `fig3_study_vs_final.png` - study hours and finals have a moderate positive association.
4. `fig4_correlation_by_attendance.png` - the study-score link holds in three attendance bands but not below 70%.
