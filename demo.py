#!/usr/bin/env python3
"""
Quick demo of Student DBMS with SQLite
"""
import sqlite3
from sqlite3 import Error

DB_PATH = "student_db_demo.sqlite"

def connect_db():
    try:
        return sqlite3.connect(DB_PATH)
    except Error as e:
        print(f"❌ Database Connection Error: {e}")
        return None

def setup_database():
    try:
        conn = connect_db()
        if conn is None:
            return False
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                roll_no TEXT UNIQUE NOT NULL,
                course TEXT NOT NULL,
                marks INTEGER
            )
        """)
        conn.commit()
        print("✅ Database 'student_db.sqlite' ready!")
        conn.close()
        return True
    except Error as e:
        print(f"❌ Setup Error: {e}")
        return False

def add_student(name, roll_no, course, marks):
    conn = connect_db()
    if conn is None:
        return
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO students (name, roll_no, course, marks) VALUES (?, ?, ?, ?)",
            (name, roll_no, course, marks)
        )
        conn.commit()
        print(f"✅ Student '{name}' added successfully!")
    except Error as e:
        if "UNIQUE constraint failed" in str(e):
            print("❌ Roll number already exists!")
        else:
            print(f"❌ Error: {e}")
    finally:
        conn.close()

def view_students():
    conn = connect_db()
    if conn is None:
        return
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM students")
        data = cursor.fetchall()
        if data:
            print("\n--- All Students ---")
            print(f"{'ID':<5} {'Name':<20} {'Roll No':<15} {'Course':<20} {'Marks':<10}")
            print("-" * 70)
            for row in data:
                print(f"{row[0]:<5} {row[1]:<20} {row[2]:<15} {row[3]:<20} {row[4]:<10}")
        else:
            print("⚠️ No students found in database!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

# Demo
print("=" * 70)
print("STUDENT DBMS - SQLite Demo")
print("=" * 70)

setup_database()

print("\n➕ Adding test students...")
add_student("Alice Johnson", "CSE001", "Computer Science", 92)
add_student("Bob Smith", "CSE002", "Computer Science", 88)
add_student("Carol White", "ECE001", "Electronics", 95)

print("\n📋 All Students:")
view_students()

print("\n✅ Demo completed successfully!")
print("=" * 70)
print("\nYou can now run: student_dbms.py")
print("This will give you an interactive menu to manage students.")
print("=" * 70)
