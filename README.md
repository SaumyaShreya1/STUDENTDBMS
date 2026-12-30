# Student Performance Analytics (Python, SQL, pandas)

**Question:** Which students and subjects need academic support, and how does attendance relate to marks?

**Data:** synthetic (300 students, 4 semesters, 4 subjects), generated with deliberate errors.
The attendance effect is built into the generator, so findings show the method, not real-world facts.

## Run

&#x20;   pip install -r requirements.txt
    python generate\_data.py
    python analyze.py
    python make\_excel.py


## What it does

1. Cleans duplicates, impossible values and inconsistent course names.
2. Loads a two-table SQLite database with keys and checks.
3. Answers questions in SQL (joins, CTEs, CASE, window functions).
4. Saves CSVs (usable in Excel or Power BI), charts and `output/report.md`.

## Findings and recommendations

*Write 3 findings and 1 action for each, in your own words, from `output/report.md`.*

## Limitations

Synthetic data; correlation is not causation; missing marks are excluded from averages.

## Excel dashboard

`output/student\_dashboard.xlsx`: course and semester dropdowns, key figures, two charts and an at-risk list.

