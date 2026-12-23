# Task 1 – AI/ML Environment Setup, Python Foundations & Data Exploration

Set up a Python AI/ML workspace, then load, clean, analyse and visualise two datasets and write up the findings.
The full brief is in [`Task1_Brief.pdf`](Task1_Brief.pdf).

## Contents

```
task1/
├── Task1_Brief.pdf                 # The task brief
├── data/
│   ├── raw/student-por.csv         # Original Student Performance data (never edited)
│   ├── student_performance_clean.csv
│   ├── iris.csv                    # Original Iris data
│   └── iris_clean.csv
├── notebooks/
│   ├── student_performance_eda.ipynb   # Mini project: Student Performance Data Explorer
│   └── iris_eda.ipynb                  # Part G: Iris advanced challenge
├── src/
│   └── build_report.py             # Builds the PDF report from the cleaned data and charts
├── images/                         # Student charts
│   └── iris/                       # Iris charts
├── reports/
│   └── Task1_EDA_Report.pdf        # EDA findings report
└── models/                         # Empty: no models in Task 1
```

## Datasets

| Dataset | Rows × columns | Source |
|---|---|---|
| Student Performance (Portuguese course) | 649 × 33 | P. Cortez & A. Silva (2008), UCI Machine Learning Repository |
| Iris | 150 × 5 | R. A. Fisher (1936) |

Student grades G1, G2 and G3 (final) are on a 0–20 scale, and 10 is the pass mark.

## How to run

From the repository root, with the virtual environment active (see the [main README](../README.md)):

```bash
jupyter notebook task1/notebooks/
```

Open each notebook and choose **Run All**. The notebooks write the cleaned CSVs to `data/` and the charts to `images/`.
Then rebuild the report:

```bash
python task1/src/build_report.py
```

## Key findings

**Student Performance**
- Mean final grade is 11.9 / 20, and 84.6% of students pass.
- The period 2 grade predicts the final grade best (r = 0.92).
- Past failures are the strongest negative factor (r = −0.39). Students with any past failures average below the pass mark.
- Students who want higher education average 12.3, against 8.8 for those who don't.
- Pass rate is 92% at school GP and 70% at MS.

**Iris**
- Petal measurements separate the species. Sepal measurements don't.
- Setosa is perfectly separable. Versicolor and virginica overlap slightly.
- Two simple rules based on petal size classify 96% of flowers correctly.

The full analysis is in the notebooks and in [`reports/Task1_EDA_Report.pdf`](reports/Task1_EDA_Report.pdf).
