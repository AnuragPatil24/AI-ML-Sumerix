# AI-ML-Internship

Task 1: AI/ML development environment setup, Python foundations and data exploration.

## Project structure

```
AI-ML-Internship/
├── data/             # Raw and cleaned datasets (CSV)
├── notebooks/        # Jupyter notebooks (EDA, experiments)
├── src/              # Reusable Python scripts
├── reports/          # PDF/Markdown reports of findings
├── images/           # Saved plots and screenshots
├── models/           # Trained models (later tasks)
├── requirements.txt  # Python dependencies
├── README.md
└── .gitignore
```

## Setup

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/macOS
pip install -r requirements.txt
jupyter notebook
```

## Dataset

**UCI Student Performance – Portuguese course** (`data/raw/student-por.csv`): 649 students, 33 features.
Grades G1, G2 and G3 (final) are on a 0–20 scale.
Source: P. Cortez & A. Silva (2008), UCI Machine Learning Repository.

- Raw data: `data/raw/student-por.csv`
- Cleaned data: `data/student_performance_clean.csv`

## Notebook

[`notebooks/student_performance_eda.ipynb`](notebooks/student_performance_eda.ipynb) covers loading, exploring and cleaning the data, descriptive statistics, visualizations and key findings. The charts are saved in `images/`.
