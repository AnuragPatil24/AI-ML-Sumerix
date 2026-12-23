# AI/ML Internship

Work for the Artificial Intelligence & Machine Learning internship. Each task has its own folder. All tasks share one Python environment.

## Tasks

| Task | Topic | Status |
|---|---|---|
| [Task 1](task1/) | Environment setup, Python foundations and exploratory data analysis | Complete |
| Task 2 | Machine learning fundamentals: preprocessing, feature engineering, baseline models | Not started |

## Repository structure

```
AI-ML-Internship/
├── README.md            # This file: overview and index of tasks
├── requirements.txt     # Python libraries for all tasks
├── .gitignore           # Files Git skips (virtual environment, caches)
├── .gitattributes       # Treats PDFs, images and zips as binary
├── venv_AIMLIntern/     # Virtual environment (local only, not on GitHub)
│
├── task1/               # One folder per task
│   ├── README.md        # Task summary, how to run, key findings
│   ├── TaskN_Brief.pdf  # The task brief
│   ├── data/            # Datasets: raw/ holds originals, cleaned files sit beside it
│   ├── notebooks/       # Jupyter notebooks for analysis
│   ├── src/             # Reusable Python scripts
│   ├── images/          # Saved charts
│   ├── reports/         # Final documents (PDF reports)
│   └── models/          # Trained models (from Task 2 on)
│
└── task2/ …             # Later tasks follow the same layout
```

Every task folder uses the same layout, so the files are easy to find in any task.

## Conventions

- **Raw data is never edited.** Cleaning steps always write a new file.
- **Paths are relative** (e.g. `../data/...` from a notebook), so the project runs on any computer.
- **Notebooks are for exploring. Scripts in `src/` are for repeatable steps.**
- **When a task builds on an earlier one**, it reads that task's cleaned data from its folder (e.g. `../../task1/data/student_performance_clean.csv`) and doesn't copy it.
- **Each submitted task is tagged in Git** (`task-1`, `task-2`, …) so the exact submitted version can always be found.

## Setup

Requires Python 3.12 or later and Git.

```bash
git clone https://github.com/AnuragPatil24/AI-ML-Sumerix.git
cd AI-ML-Sumerix

python -m venv venv_AIMLIntern
venv_AIMLIntern\Scripts\activate          # Windows
source venv_AIMLIntern/bin/activate       # Linux/macOS

pip install -r requirements.txt
jupyter notebook
```

## Tools

Python · NumPy · Pandas · Matplotlib · Seaborn · Jupyter · ReportLab · Git · VS Code
