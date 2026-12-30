"""Builds output/student_dashboard.xlsx (run analyze.py first)."""
import sqlite3
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill
from openpyxl.worksheet.datavalidation import DataValidation

db = sqlite3.connect("output/analytics.db")
df = pd.read_sql("SELECT roll_no, course, semester, subject, marks, attendance FROM scores JOIN students USING (roll_no)", db)
risk = pd.read_sql("SELECT roll_no, course FROM students JOIN scores USING (roll_no) GROUP BY roll_no "
                   "HAVING AVG(marks)<50 AND AVG(attendance)<75 ORDER BY AVG(marks)", db)
wb = Workbook(); d = wb.active; d.title = "Dashboard"
data = wb.create_sheet("Data"); r = wb.create_sheet("At Risk")
data.append(list(df.columns))
for row in df.astype(object).where(df.notna(), None).values.tolist():
    data.append(row)
data.auto_filter.ref = data.dimensions; data.freeze_panes = "A2"
n = len(df) + 1
col = lambda c: f"Data!${c}$2:${c}${n}"
C, S, SUB, M, A = map(col, "BCDEF")

d["A1"] = "Student Performance Dashboard (synthetic data)"
d["A3"], d["B3"], d["A4"], d["B4"] = "Course", "All", "Semester", "All"
d["C3"] = "Pick from the yellow cells"
for cell, items in (("B3", "All,BCA,BBA,BSc"), ("B4", "All,1,2,3,4")):
    v = DataValidation(type="list", formula1=f'"{items}"'); d.add_data_validation(v); v.add(cell)
    d[cell].fill = PatternFill("solid", fgColor="FFFF00")
# helper cells for the filters
d["H3"] = '=IF(B3="All","*",B3)'
d["H4"] = '=IF(B4="All",1,VALUE(B4))'
d["I4"] = '=IF(B4="All",4,VALUE(B4))'
for c in "HI": d.column_dimensions[c].hidden = True
F = f'{C},$H$3,{S},">="&$H$4,{S},"<="&$I$4'
d["A6"], d["A7"], d["A8"] = "Average marks", "Pass rate", "Records with marks"
d["B6"] = f'=IFERROR(AVERAGEIFS({M},{F}),0)'
d["B8"] = f'=COUNTIFS({M},">=0",{F})'
d["B7"] = f'=IFERROR(COUNTIFS({M},">=40",{F})/B8,0)'
d["B6"].number_format = "0.0"; d["B7"].number_format = "0.0%"

d.append([]); d["A10"], d["B10"] = "Subject", "Fail rate"
for i, sub in enumerate(["Maths", "Statistics", "Programming", "English"], 11):
    d[f"A{i}"] = sub
    d[f"B{i}"] = f'=IFERROR(COUNTIFS({SUB},A{i},{M},"<40",{F})/COUNTIFS({SUB},A{i},{M},">=0",{F}),0)'
    d[f"B{i}"].number_format = "0.0%"
d["A17"], d["B17"] = "Attendance", "Average marks"
for i, (label, lo, hi) in enumerate([("Below 60", 0, 59), ("60-74", 60, 74), ("75-89", 75, 89), ("90+", 90, 100)], 18):
    d[f"A{i}"] = label
    d[f"B{i}"] = f'=IFERROR(AVERAGEIFS({M},{A},">={lo}",{A},"<={hi}",{F}),0)'
    d[f"B{i}"].number_format = "0.0"

for title, top, bottom, anchor in (("Fail rate by subject", 10, 14, "D5"), ("Average marks by attendance", 17, 21, "D21")):
    ch = BarChart(); ch.title = title; ch.width, ch.height = 14, 7
    ch.add_data(Reference(d, min_col=2, min_row=top, max_row=bottom), titles_from_data=True)
    ch.set_categories(Reference(d, min_col=1, min_row=top + 1, max_row=bottom))
    ch.legend = None; ch.roundedCorners = False; ch.title.overlay = False
    ch.x_axis.delete = False; ch.y_axis.delete = False
    d.add_chart(ch, anchor)

r.append(["Roll no", "Course", "Average marks", "Average attendance"])
for i, (roll, course) in enumerate(risk.values.tolist(), 2):
    r.append([roll, course, f'=AVERAGEIFS({M},{col("A")},A{i})', f'=AVERAGEIFS({A},{col("A")},A{i})'])
    r[f"C{i}"].number_format = r[f"D{i}"].number_format = "0.0"
r["F1"] = "All semesters. Rule: marks < 50 and attendance < 75. List is fixed; rerun the script for new data."

for ws in wb:
    for row in ws.iter_rows():
        for c in row: c.font = Font(name="Arial", bold=c.row == 1 or c.coordinate in ("A10", "B10", "A17", "B17") and ws is d)
    for c in "ABCD": ws.column_dimensions[c].width = 22
d["A1"].font = Font(name="Arial", bold=True, size=16)
wb.save("output/student_dashboard.xlsx")
