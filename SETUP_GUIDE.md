# Student DBMS - Setup Guide (SQLite Version)

## Good News! No Setup Required!

SQLite is built-in with Python. No database installation, no passwords, no authentication needed!

## Quick Start (30 seconds)

```powershell
cd C:\Users\hp\studentdbms
python student_dbms.py
```

That's it! Your database will be created automatically on first run.

## System Requirements

- Windows 10/11
- Python 3.13+ (already installed)
- Terminal/PowerShell

## Running the Application

### Option 1: Direct Command
```powershell
C:/Users/hp/studentdbms/.venv/Scripts/python.exe student_dbms.py
```

### Option 2: Batch File
```powershell
.\run.bat
```

### Option 3: Demo with Sample Data
```powershell
C:/Users/hp/studentdbms/.venv/Scripts/python.exe demo.py
```

## Database

**Type:** SQLite (file-based, no server)
**File:** `student_db.sqlite` (auto-created)
**Location:** Project folder
**Backup:** Just copy the .sqlite file!

## Features

✅ Add Student - Add new student records
✅ View All Students - Display all students
✅ Search Student - Find student by roll number
✅ Update Marks - Modify student marks
✅ Delete Student - Remove student record
✅ Error Handling - Graceful error messages
✅ No Authentication - No passwords needed!

## Troubleshooting

### "UNIQUE constraint failed: roll_no"
This roll number already exists. Use a different one.

### "No students found"
Database is empty. Add students first!

### Database file missing?
It will be created automatically on first run.

### Application won't start?
Make sure you're in the correct directory:
```powershell
cd C:\Users\hp\studentdbms
```

## Backup Your Data

```powershell
# Backup
Copy-Item student_db.sqlite student_db_backup.sqlite

# Restore
Copy-Item student_db_backup.sqlite student_db.sqlite

# Start fresh
Remove-Item student_db.sqlite
```

## That's All!

No MySQL, no passwords, no complicated setup.
Just run and start managing students!

Ready to go! 🎓
