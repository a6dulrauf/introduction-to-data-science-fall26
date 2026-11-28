# What is going on with our final-exam results?

**The short answer.** In this file of 360 students, the three sections have similar typical final scores, but Section C is much more spread out and has more high scores. Study hours and finals are moderately positively associated, and attendance is part of the picture without explaining the association away. None of this proves that studying more causes higher marks.

## Finding 1: Section C is wider, not clearly better

All three sections have 120 students. Median finals are 51.0 with IQR 13.25 in A, 50.5 with IQR 16.25 in B, and 53.0 with IQR 20.50 in C. The largest median gap is 2.5 points, and the 95% bootstrap intervals overlap ([49, 53], [47, 53], [49, 56]); a permutation check of C versus A+B gives *p* = 0.37. What does differ is the spread and the top tail: C's SD is 16.6 versus 10.9 and 12.2, its 95th percentile is 81.2 versus 69.1 and 66.1, and 17 of 120 C students score 70+ versus 6 in A and 4 in B. C's lower quartile (41.75) equals B's, so the extra spread is mostly at the top, not a uniform shift. The data show a difference in spread more clearly than a difference in typical score.

## Finding 2: Study time and finals move together, moderately

Pearson *r* = 0.371 (95% CI 0.278 to 0.457), Spearman 0.406, *R²* = 0.137. Study hours share about 14% of the variation in finals; the least-squares line is +0.75 marks per hour (95% CI 0.45 to 1.07). The scatter is wide: students with similar hours can differ by 40 points. The pattern survives the extremes: excluding reports above 30 h/week gives *r* = 0.394, excluding the 51.6 h case gives 0.428, and excluding the two zero finals gives 0.376. This is a real pattern in the sample, not a rule for an individual student.

## Finding 3: Attendance is part of the picture, not the explanation

Attendance correlates 0.320 with finals and 0.240 with study hours. Controlling for attendance reduces the study-final correlation only from 0.371 to 0.320, so attendance does not explain it away. Within attendance bands the correlation is 0.44 (70-80%, n = 94), 0.32 (80-90%, n = 105) and 0.43 (90-100%, n = 104), but 0.05 below 70% (n = 57). Students who attend least also report fewer study hours (median 7.1 versus 9.0-11.4) and have lower finals (median 43 versus 50-57). The link is not uniform, and the lowest band may be dominated by other problems.

## Limitation 1: the data are observational and self-reported

Sections were not randomly assigned, study hours are not measured, and prior ability, motivation, study quality, teaching quality, home environment and exam difficulty are missing. Any of these could produce both more study and higher marks, or work in the opposite direction if students who expect to do well study more. A correlation of 0.37 cannot answer "what would happen if we made students study one more hour?"

## Limitation 2: this is one file, one term and 360 students

The two zeros and the 215-260 minute commutes are ambiguous, and the 51.6 h/week report may be a decimal error. I kept them and checked sensitivity, but the results describe this sample, not all students. The 2-3 point section differences are small relative to the spread, so they should not be used to rank sections or teachers.

## The misleading summary I deliberately avoided

I did not write "Section C is the best section: its median is highest" or "each extra study hour adds 0.75 marks". The first turns a 2-point median gap, with overlapping intervals and much wider spread, into a ranking. The second turns a moderate observational association into a causal promise and extrapolates beyond the observed range. A defensible headline is: **"Section C's finals are more spread out, and students who report more study hours tend to score higher, but the data cannot show that either difference is caused by the section or by study time."**

## What I would ask for next

Prior-term grades, recorded (not self-reported) study time, the section-assignment rule, and the exam rules for absences and zeros. A small randomised study-support trial would answer the causal question that this file cannot.
