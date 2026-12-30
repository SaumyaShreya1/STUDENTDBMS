
# Student Database Management System

A Streamlit app to manage student marks, built with Python and SQLite.

## Features
- Add or update student marks by course
- Search records by roll number or name
- Course report: average, top mark and pass percentage, with a chart
- Delete a student and their marks
- Pytest tests for the database functions

## Database design
`students`, `courses` and `marks` tables linked by foreign keys.

## Run it
```
pip install -r requirements.txt
streamlit run app.py
```

## Test it
```
python -m pytest test_db.py
```.
