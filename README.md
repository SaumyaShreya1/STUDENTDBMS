
# Student Performance Analytics (Python, SQL, Excel)

**Question:** Which students and subjects need academic support, and how does attendance relate to marks?

**Data:** synthetic (300 students, 4 semesters, 4 subjects), generated with deliberate errors.
The attendance and subject difficulty patterns are built into the generator, so findings show the method, not real-world facts.

## Dashboard
![Dashboard](dashboard.png)

The Excel file `output/student_dashboard.xlsx` has course and semester dropdowns, key figures, two charts and an at-risk list.

## Findings and recommendations
1. Maths has the highest fail rate (12.3%). Action: add remedial Maths sessions.
2. Fail rate is 22.3% below 60% attendance and 1.8% at 90% or above. Action: follow up early with low-attendance students.
3. 41 of 300 students average under 50 marks with under 75% attendance. Action: start mentoring with this group.

## What it does
- Cleans duplicates, impossible values and inconsistent course names.
- Loads a two-table SQLite database with keys and checks.
- Answers questions in SQL (joins, CTEs, CASE, window functions).
- Saves CSVs, charts, a report and an Excel dashboard.

## Run
```
pip install -r requirements.txt
python generate_data.py
python analyze.py
python make_excel.py
```

## Limitations
Synthetic data; correlation is not causation; missing marks are excluded from averages.
