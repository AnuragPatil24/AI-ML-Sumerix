"""Generate a synthetic student performance dataset at data/student_data.csv.

The data is randomly generated (seeded, so it is reproducible) and is NOT real
student data. A few missing values and duplicate rows are added on purpose so
the cleaning steps in the notebook have something to do.
"""
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
N_STUDENTS = 500
OUT_PATH = Path(__file__).resolve().parent.parent / "data" / "student_data.csv"


def generate(n: int = N_STUDENTS, seed: int = SEED) -> pd.DataFrame:
    rng = np.random.default_rng(seed)

    gender = rng.choice(["female", "male"], size=n)
    parental_edu = rng.choice(
        ["some high school", "high school", "some college",
         "associate's degree", "bachelor's degree", "master's degree"],
        size=n, p=[0.15, 0.20, 0.22, 0.20, 0.13, 0.10],
    )
    lunch = rng.choice(["standard", "free/reduced"], size=n, p=[0.65, 0.35])
    prep = rng.choice(["none", "completed"], size=n, p=[0.64, 0.36])
    study_hours = np.clip(rng.normal(5, 2, n), 0, 12).round(1)
    attendance = np.clip(rng.normal(88, 8, n), 50, 100).round(1)

    edu_bonus = pd.Series(parental_edu).map({
        "some high school": -3, "high school": -2, "some college": 0,
        "associate's degree": 1, "bachelor's degree": 3, "master's degree": 4,
    }).to_numpy()

    # A shared "ability" term makes the three scores correlate with each other.
    ability = rng.normal(0, 8, n)
    base = (50 + ability + edu_bonus
            + np.where(lunch == "standard", 5, 0)
            + np.where(prep == "completed", 6, 0)
            + 1.8 * study_hours + 0.15 * (attendance - 88))

    def score(offset):
        return np.clip(base + offset + rng.normal(0, 5, n), 0, 100).round()

    math = score(np.where(gender == "male", 4, -1))
    reading = score(np.where(gender == "female", 4, -1))
    writing = np.clip(0.7 * reading + 0.3 * base + rng.normal(0, 4, n), 0, 100).round()

    df = pd.DataFrame({
        "Student ID": [f"S{i:04d}" for i in range(1, n + 1)],
        "Gender": gender,
        "Parental Education": parental_edu,
        "Lunch": lunch,
        "Test Prep": prep,
        "Study Hours": study_hours,
        "Attendance %": attendance,
        "Math Score": math,
        "Reading Score": reading,
        "Writing Score": writing,
    })

    # Inject ~3% missing values into a few columns.
    for col in ["Study Hours", "Attendance %", "Math Score", "Reading Score"]:
        idx = rng.choice(n, size=int(n * 0.03), replace=False)
        df.loc[idx, col] = np.nan

    # Add 10 exact duplicate rows.
    dupes = df.sample(10, random_state=seed)
    return pd.concat([df, dupes], ignore_index=True)


if __name__ == "__main__":
    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    data = generate()
    data.to_csv(OUT_PATH, index=False)
    print(f"Wrote {len(data)} rows to {OUT_PATH}")
