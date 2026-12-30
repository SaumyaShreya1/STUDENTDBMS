"""Clean raw data, load SQLite, run SQL, save tables, charts and a report."""
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

out = Path("output"); out.mkdir(exist_ok=True)
students = pd.read_csv("data/students_raw.csv")
scores = pd.read_csv("data/scores_raw.csv")

# 1. Clean
students["course"] = students["course"].str.strip().str.upper().replace({"BSC": "BSc"})
raw = len(scores)
scores = scores.drop_duplicates(["roll_no", "semester", "subject"])
dups = raw - len(scores)
bad = scores["marks"].notna() & ~scores["marks"].between(0, 100)
scores.loc[bad, "marks"] = None
missing = int(scores["marks"].isna().sum())

# 2. Load
db = sqlite3.connect(out / "analytics.db")
db.executescript(Path("sql/schema.sql").read_text())
students.to_sql("students", db, if_exists="append", index=False)
scores.to_sql("scores", db, if_exists="append", index=False)

# 3. Query
res = {}
for block in Path("sql/queries.sql").read_text().split("-- name: ")[1:]:
    name, query = block.split("\n", 1)
    res[name] = pd.read_sql(query, db)
    res[name].to_csv(out / f"{name}.csv", index=False)

# 4. Charts
for name, x, y, title in [
    ("attendance_bands", "band", "avg_marks", "Average marks by attendance band"),
    ("subject_difficulty", "subject", "fail_pct", "Fail rate (%) by subject")]:
    ax = res[name].plot.bar(x=x, y=y, legend=False, title=title, rot=0, figsize=(7, 4))
    ax.bar_label(ax.containers[0]); ax.set_xlabel("")
    plt.tight_layout(); plt.savefig(out / f"{name}.png", dpi=150); plt.close()

# 5. Report
def table(df):
    rows = [list(df.columns), ["---"] * len(df.columns)] + df.astype(str).values.tolist()
    return "\n".join("| " + " | ".join(map(str, r)) + " |" for r in rows)

corr = scores["marks"].corr(scores["attendance"])
report = ["# Student performance report (synthetic data)",
  f"Cleaning: {dups} duplicate rows removed, {int(bad.sum())} impossible marks blanked, "
  f"{missing} missing marks in total (left blank, not filled).",
  f"Attendance vs marks correlation: {corr:.2f}. At-risk students: {len(res['at_risk_students'])}."]
for name in ["course_performance", "subject_difficulty", "attendance_bands", "semester_trend"]:
    report += [f"## {name.replace('_', ' ').title()}", table(res[name])]
(out / "report.md").write_text("\n\n".join(report))
print("\n\n".join(report))
