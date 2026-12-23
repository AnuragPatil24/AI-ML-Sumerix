"""Build the Task 1 EDA report as a PDF: reports/Task1_EDA_Report.pdf.

Every number in the report is computed from the cleaned CSVs in data/, and
the charts are the PNGs the notebooks save to images/. Re-run the notebooks
first if the data changes, then run:

    python src/build_report.py
"""
from datetime import date
from pathlib import Path

import pandas as pd
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import (Image, KeepTogether, PageBreak, Paragraph,
                                SimpleDocTemplate, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
DATA, IMG, OUT = ROOT / "data", ROOT / "images", ROOT / "reports" / "Task1_EDA_Report.pdf"
PAGE_W = A4[0] - 4 * cm

styles = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=styles["Heading1"], fontSize=16, spaceBefore=6, spaceAfter=8,
                    textColor=colors.HexColor("#1F3A5F"))
H2 = ParagraphStyle("H2", parent=styles["Heading2"], fontSize=12.5, spaceBefore=10, spaceAfter=5,
                    textColor=colors.HexColor("#1F3A5F"))
BODY = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=10, leading=14, spaceAfter=5)
BULLET = ParagraphStyle("Bullet", parent=BODY, leftIndent=14, bulletIndent=4, spaceAfter=3)
CAPTION = ParagraphStyle("Caption", parent=BODY, fontSize=8.5, textColor=colors.grey,
                         alignment=TA_CENTER, spaceAfter=10)
TITLE = ParagraphStyle("Title", parent=styles["Title"], fontSize=20, leading=24,
                       textColor=colors.HexColor("#1F3A5F"))


def p(text, style=BODY):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(t, BULLET, bulletText="•") for t in items]


def figure(path, caption, width=PAGE_W):
    from reportlab.lib.utils import ImageReader
    iw, ih = ImageReader(str(path)).getSize()
    img = Image(str(path), width=width, height=width * ih / iw)
    return KeepTogether([img, p(caption, CAPTION)])


def table(rows, col_widths=None, header=True):
    t = Table(rows, colWidths=col_widths, hAlign="LEFT")
    style = [
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#BBBBBB")),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]
    if header:
        style += [("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F3A5F")),
                  ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                  ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold")]
    t.setStyle(TableStyle(style))
    return t


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.grey)
    canvas.drawString(2 * cm, 1.2 * cm, "Task 1 – EDA Report")
    canvas.drawRightString(A4[0] - 2 * cm, 1.2 * cm, f"Page {doc.page}")
    canvas.restoreState()


# --------------------------------------------------------------------------- #
# Student performance numbers
# --------------------------------------------------------------------------- #
def student_section():
    raw = pd.read_csv(DATA / "raw" / "student-por.csv")
    d = pd.read_csv(DATA / "student_performance_clean.csv")
    grades = ["grade_1", "grade_2", "final_grade"]
    corr = d.select_dtypes("number").corr()["final_grade"]
    by_fail = d.groupby("failures")["final_grade"].agg(["count", "mean"])
    by_higher = d.groupby("wants_higher_edu")["final_grade"].mean()
    pass_school = d.groupby("school")["passed"].mean()
    zero = d[d["zero_final"]]

    s = []
    s.append(p("2. Mini Project – Student Performance Data Explorer", H1))
    s.append(p("2.1 Dataset", H2))
    s.append(p(
        f"UCI <i>Student Performance</i> dataset, Portuguese-language course (Cortez &amp; Silva, 2008). "
        f"It holds <b>{len(raw)} students</b> from two Portuguese secondary schools (GP and MS) and "
        f"<b>{raw.shape[1]} columns</b> covering demographics, family background, study habits and "
        f"social life. Grades are on a 0–20 scale: G1 and G2 are the two period grades, G3 is the final "
        f"grade and the main variable of interest. A final grade of 10 or above is a pass."))

    s.append(p("2.2 Data quality and cleaning", H2))
    s += bullets([
        f"<b>Missing values:</b> {int(raw.isnull().sum().sum())}. <b>Duplicate rows:</b> "
        f"{int(raw.duplicated().sum())}. No rows needed to be filled or removed.",
        "<b>Renamed</b> 21 cryptic columns to clear snake_case names (e.g. <i>Medu</i> → "
        "<i>mother_edu</i>, <i>G3</i> → <i>final_grade</i>).",
        "<b>Converted</b> 13 yes/no text columns to True/False.",
        f"<b>Added</b> a <i>passed</i> column (final grade ≥ 10) and a <i>zero_final</i> flag for the "
        f"{len(zero)} students with a final grade of 0. Their period grades averaged "
        f"{zero.grade_1.mean():.1f} and {zero.grade_2.mean():.1f}, so they most likely dropped out "
        f"or missed the exam. They're kept but flagged.",
        "Saved the result as <i>data/student_performance_clean.csv</i>.",
    ])

    s.append(p("2.3 Descriptive statistics", H2))
    rows = [["Grade", "Mean", "Median", "Mode", "Std dev", "Min", "Max"]]
    for g, name in zip(grades, ["G1 (period 1)", "G2 (period 2)", "G3 (final)"]):
        rows.append([name, f"{d[g].mean():.2f}", f"{d[g].median():.0f}", f"{d[g].mode()[0]:.0f}",
                     f"{d[g].std():.2f}", f"{d[g].min():.0f}", f"{d[g].max():.0f}"])
    s.append(table(rows, [3.4 * cm] + [2 * cm] * 6))
    s.append(Spacer(1, 6))
    s.append(p(f"Overall pass rate: <b>{d.passed.mean():.1%}</b>. "
               f"Pass rate by school: GP <b>{pass_school['GP']:.1%}</b>, MS <b>{pass_school['MS']:.1%}</b>."))

    s.append(figure(IMG / "01_final_grade_histogram.png",
                    "Figure 1 – Final grade distribution. The red line marks the pass mark (10).",
                    width=PAGE_W * 0.72))
    s.append(figure(IMG / "03_boxplots_failures_studytime.png",
                    "Figure 2 – Final grade by number of past failures (left) and weekly study time (right)."))
    s.append(figure(IMG / "04_scatter_g2_g3.png",
                    "Figure 3 – Period 2 grade vs final grade. The points at G3 = 0 are the likely drop-outs.",
                    width=PAGE_W * 0.7))

    s.append(p("2.4 What drives the final grade", H2))
    top = corr.drop("final_grade").sort_values()
    rows = [["Feature", "Correlation with final grade"]]
    for f in list(top.index[:4]) + list(top.index[-5:]):
        rows.append([f, f"{top[f]:+.2f}"])
    s.append(table(rows, [6 * cm, 5 * cm]))
    s.append(Spacer(1, 6))
    s.append(figure(IMG / "06_final_grade_by_factors.png",
                    "Figure 4 – Mean final grade split by four yes/no factors."))

    s.append(p("2.5 Key findings", H2))
    s += bullets([
        f"<b>Earlier grades are by far the strongest predictors:</b> G2 correlates "
        f"{corr['grade_2']:.2f} and G1 {corr['grade_1']:.2f} with the final grade. Students rarely "
        f"change performance band during the year.",
        f"<b>Past failures are the strongest warning sign</b> (r = {corr['failures']:+.2f}). Students "
        f"with no failures average {by_fail.loc[0, 'mean']:.1f}. Students with one or more average "
        f"{by_fail.loc[1:, 'mean'].min():.1f}–{by_fail.loc[1:, 'mean'].max():.1f}, which is below the pass mark.",
        f"<b>Ambition matters:</b> students who want to go on to higher education average "
        f"{by_higher[True]:.1f} against {by_higher[False]:.1f} for those who don't.",
        f"<b>Study time and parents' education</b> help moderately (r = {corr['study_time']:+.2f}, "
        f"{corr['mother_edu']:+.2f} mother, {corr['father_edu']:+.2f} father).",
        f"<b>Alcohol use is linked to lower grades</b> (workday {corr['workday_alcohol']:+.2f}, "
        f"weekend {corr['weekend_alcohol']:+.2f}). Absences show only a weak link "
        f"({corr['absences']:+.2f}).",
        f"<b>There's a large gap between the schools:</b> {pass_school['GP']:.0%} pass at GP vs "
        f"{pass_school['MS']:.0%} at MS. It's worth finding out why before building a model.",
    ])
    return s


# --------------------------------------------------------------------------- #
# Iris numbers
# --------------------------------------------------------------------------- #
def iris_section():
    raw = pd.read_csv(DATA / "iris.csv")
    d = pd.read_csv(DATA / "iris_clean.csv")
    F = ["sepal_length_cm", "sepal_width_cm", "petal_length_cm", "petal_width_cm"]
    corr = d[F].corr()
    means = d.groupby("species")[F].mean()
    rng = d.groupby("species")["petal_length_cm"].agg(["min", "max"])
    within = {sp: g[F].corr().loc["sepal_length_cm", "sepal_width_cm"] for sp, g in d.groupby("species")}
    pred = d.apply(lambda r: "setosa" if r.petal_length_cm < 2.5
                   else ("versicolor" if r.petal_width_cm < 1.75 else "virginica"), axis=1)
    acc = (pred == d.species).mean()

    s = []
    s.append(p("3. Advanced Challenge – Iris Dataset", H1))
    s.append(p("3.1 Dataset and cleaning", H2))
    s.append(p(
        f"The classic Iris dataset (Fisher, 1936): <b>{len(raw)} flowers</b> from three species "
        f"(setosa, versicolor, virginica), each with four measurements in cm. It has "
        f"{int(raw.isnull().sum().sum())} missing values and {int(raw.duplicated().sum())} exact duplicate "
        f"row, which was removed, leaving {len(d)} rows. Columns were renamed to include units "
        f"(e.g. <i>petal_length_cm</i>). The result is saved as <i>data/iris_clean.csv</i>."))

    s.append(p("3.2 Mean measurements by species (cm)", H2))
    rows = [["Species", "Sepal length", "Sepal width", "Petal length", "Petal width"]]
    for sp in means.index:
        rows.append([sp] + [f"{means.loc[sp, f]:.2f}" for f in F])
    s.append(table(rows, [3 * cm] + [3.1 * cm] * 4))
    s.append(Spacer(1, 6))

    s.append(figure(IMG / "iris" / "03_scatter.png",
                    "Figure 5 – Petal dimensions (left) separate the species cleanly. "
                    "Sepal dimensions (right) overlap."))
    s.append(figure(IMG / "iris" / "02_boxplots.png",
                    "Figure 6 – Distribution of each measurement by species."))
    s.append(figure(IMG / "iris" / "05_correlation_heatmap.png",
                    "Figure 7 – Correlation between the four measurements (all species together).",
                    width=PAGE_W * 0.55))

    s.append(p("3.3 Key findings", H2))
    s += bullets([
        "<b>Petals tell the species apart, sepals don't.</b> Mean petal length rises from "
        f"{means.loc['setosa', 'petal_length_cm']:.2f} cm (setosa) to "
        f"{means.loc['versicolor', 'petal_length_cm']:.2f} (versicolor) and "
        f"{means.loc['virginica', 'petal_length_cm']:.2f} (virginica).",
        f"<b>Setosa is perfectly separable:</b> its petal length ({rng.loc['setosa', 'min']:.1f}–"
        f"{rng.loc['setosa', 'max']:.1f} cm) never reaches the smallest versicolor petal "
        f"({rng.loc['versicolor', 'min']:.1f} cm).",
        f"<b>Versicolor and virginica overlap</b> for petal lengths of {rng.loc['virginica', 'min']:.1f}–"
        f"{rng.loc['versicolor', 'max']:.1f} cm. This is where a classifier will make mistakes.",
        f"<b>Petal length and width are almost perfectly correlated</b> "
        f"(r = {corr.loc['petal_length_cm', 'petal_width_cm']:.2f}), so they carry overlapping information.",
        f"<b>Watch out for a misleading correlation (Simpson's paradox):</b> across all flowers, sepal "
        f"length and width look unrelated (r = {corr.loc['sepal_length_cm', 'sepal_width_cm']:+.2f}). "
        f"Within each species, though, they're positively related "
        f"({within['setosa']:.2f}, {within['versicolor']:.2f}, {within['virginica']:.2f}).",
        f"<b>Two simple rules already classify {acc:.0%} of flowers correctly:</b> petal length "
        f"&lt; 2.5 cm → setosa; else petal width &lt; 1.75 cm → versicolor; else virginica. "
        f"This is the baseline a Task 2 model must beat.",
    ])
    return s


def build():
    OUT.parent.mkdir(exist_ok=True)
    doc = SimpleDocTemplate(str(OUT), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm,
                            topMargin=1.8 * cm, bottomMargin=2 * cm,
                            title="Task 1 – Exploratory Data Analysis Report")
    s = [
        p("Exploratory Data Analysis Report", TITLE),
        p("AI/ML Internship – Task 1: Development Environment Setup, Python Foundations "
          "&amp; Data Exploration", ParagraphStyle("sub", parent=BODY, alignment=TA_CENTER,
                                                  textColor=colors.grey)),
        p(date.today().strftime("%d %B %Y"),
          ParagraphStyle("date", parent=BODY, alignment=TA_CENTER, textColor=colors.grey)),
        Spacer(1, 10),
        p("1. Overview", H1),
        p("This report summarises the exploratory data analysis (EDA) done for Task 1 on two datasets: "
          "the UCI Student Performance dataset (mini project) and the Iris dataset (advanced challenge). "
          "Both followed the same workflow: <b>load → clean → analyse → visualise → draw insights</b>."),
        table([
            ["Item", "Details"],
            ["Language and tools", "Python 3.14, Jupyter Notebook, VS Code, Git"],
            ["Libraries", "NumPy, Pandas, Matplotlib, Seaborn"],
            ["Environment", "Virtual environment venv_AIMLIntern (requirements.txt)"],
            ["Notebooks", "notebooks/student_performance_eda.ipynb, notebooks/iris_eda.ipynb"],
            ["Charts", "images/ (student) and images/iris/ (Iris)"],
        ], [4 * cm, PAGE_W - 4 * cm]),
        Spacer(1, 6),
    ]
    s += student_section()
    s += iris_section()
    s.append(p("4. Conclusion", H1))
    s.append(p(
        "Both datasets were already fairly clean. The main cleaning work was renaming, type "
        "conversion, flagging unusual records and removing one duplicate. The EDA found clear "
        "signals for the modelling tasks ahead. For students, earlier grades, past failures and "
        "motivation drive the final grade. For Iris, petal measurements alone almost fully "
        "determine the species. The cleaned datasets and these baselines are the starting point "
        "for feature engineering and model training in Task 2."))
    doc.build(s, onFirstPage=footer, onLaterPages=footer)
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    build()
