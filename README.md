# Student Performance Predictor
## How to run
Download student-mat.csv from the dataset link above and place it in the project folder (or upload it to Google Colab).
Predicts a student's final maths grade (`G3`, 0 to 20) using the UCI Student Performance dataset (`student-mat.csv`, 395 students, 33 columns).

Dataset: https://archive.ics.uci.edu/dataset/320/student+performance

## Tools
Python, pandas, matplotlib, scikit-learn, Google Colab

## Data exploration
- No missing values.
- Average final grade is 10.4; 38 students have a final grade of 0.
- Strongest correlations with `G3`: `G2` (0.90), `G1` (0.80), past `failures` (-0.36).
- Students with past failures scored lower on average. The groups with 2 and 3 failures are small (17 and 16 students).

![Average final grade by past failures](failures_chart.png)

![Second period grade vs final grade](g2_vs_g3.png)

## Results
80% of students were used for training and 20% for testing (`random_state=42`).

| Model | Uses G1 and G2 | Average error (MAE) | R2 |
|---|---|---|---|
| Linear Regression | Yes | 1.65 | 0.72 |
| Random Forest | Yes | 1.17 | 0.81 |
| Random Forest | No | 3.08 | 0.27 |

With 5-fold cross-validation, the Random Forest using G1 and G2 had an average R2 of 0.87 (range 0.80 to 0.93).

## Conclusion
Random Forest did better than Linear Regression on this test split. Its performance depends heavily on the earlier period grades: without `G1` and `G2`, R2 falls from 0.81 to 0.27, so predicting the final grade before any marks are available is much less reliable.

## Limitations
- Small dataset, and only the maths course was used.
- Results come from a single train/test split; cross-validation would give a more reliable estimate.
- The model comparison and the test without G1 and G2 use a single train/test split.

## Files
- `explore.py`: loading, checks and correlations
- `chart.py`, `scatter.py`: charts
- `student_performance.ipynb`: model training
