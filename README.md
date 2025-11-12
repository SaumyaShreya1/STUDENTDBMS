# Student Database Management System (SQLite)# 🎓 Student Database Management System (MySQL)



A simple Python + SQLite based Student DBMS for college submission.A simple **Python + MySQL** based Student DBMS project for college submission.



## Features## 🚀 Features

- Add new student records- Add new student record  

- View all students in formatted table- View all students  

- Search student by roll number- Search student by roll number  

- Update student marks- Update student marks  

- Delete student records- Delete student record  

- No password authentication required!

## 🛠️ Tech Stack

## Tech Stack- **Language:** Python 3  

- Language: Python 3.13- **Database:** MySQL  

- Database: SQLite3 (built-in)- **Connector:** mysql-connector-python  

- Status: Production Ready

## ⚙️ Setup Instructions

## Quick Start

1. Install MySQL and create a root user.

No database setup needed! SQLite is built-in with Python.2. Verify MySQL is working:

   ```bash

### Run the application:   mysql -u root -p

```powershell
C:/Users/hp/studentdbms/.venv/Scripts/python.exe student_dbms.py
```

### Or use the batch file:
```powershell
.\run.bat
```

### See demo with sample data:
```powershell
C:/Users/hp/studentdbms/.venv/Scripts/python.exe demo.py
```

## File Structure

- `student_dbms.py` - Main application (interactive menu)
- `demo.py` - Demo with sample data
- `test_sqlite.py` - Database connection test
- `student_db.sqlite` - Database file (auto-created)
- `run.bat` - Easy launcher script

## Database Schema

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    roll_no TEXT UNIQUE NOT NULL,
    course TEXT NOT NULL,
    marks INTEGER
)
```

## Why SQLite?

- Built-in with Python (no installation needed)
- No MySQL setup required
- No password authentication
- Perfect for educational projects
- Single file database (portable)

## Menu Options

1. Add Student - Add new student record
2. View All Students - Display all students
3. Search Student - Find by roll number
4. Update Student Marks - Modify marks
5. Delete Student - Remove student record
6. Exit - Close application

## Troubleshooting

"UNIQUE constraint failed: roll_no"
  - A student with that roll number already exists

"No students found in database!"
  - Database is empty. Add students first!

Database file not found?
  - It will be created automatically on first run

---

Ready to go! No MySQL password headaches. Simple, secure, and portable.
