import sqlite3
from sqlite3 import Error

# ===============================
# STUDENT DATABASE MANAGEMENT SYSTEM (SQLite)
# ===============================

# ========== CONFIGURATION ==========
DB_PATH = "student_db.sqlite"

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

# ---------- CRUD FUNCTIONS ----------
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
        print("✅ Student added successfully!")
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

def search_student(roll_no):
    conn = connect_db()
    if conn is None:
        return
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT * FROM students WHERE roll_no = ?", (roll_no,))
        data = cursor.fetchone()
        if data:
            print(f"\n🎯 Student Found:")
            print(f"   ID: {data[0]}")
            print(f"   Name: {data[1]}")
            print(f"   Roll No: {data[2]}")
            print(f"   Course: {data[3]}")
            print(f"   Marks: {data[4]}")
        else:
            print("⚠️ No student found with that roll number!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

def update_marks(roll_no, new_marks):
    conn = connect_db()
    if conn is None:
        return
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE students SET marks = ? WHERE roll_no = ?", (new_marks, roll_no))
        conn.commit()
        if cursor.rowcount > 0:
            print("✅ Marks updated successfully!")
        else:
            print("⚠️ No student found with that roll number!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

def delete_student(roll_no):
    conn = connect_db()
    if conn is None:
        return
    cursor = conn.cursor()
    try:
        cursor.execute("DELETE FROM students WHERE roll_no = ?", (roll_no,))
        conn.commit()
        if cursor.rowcount > 0:
            print("🗑️ Student deleted successfully!")
        else:
            print("⚠️ No student found with that roll number!")
    except Error as e:
        print(f"❌ Error: {e}")
    finally:
        conn.close()

# ---------- MAIN MENU ----------
def menu():
    print("🔧 Initializing database...")
    if not setup_database():
        print("\n❌ Failed to initialize database. Please check your MySQL setup.")
        return
    
    while True:
        print("""
===========================
  STUDENT DBMS MAIN MENU
===========================
1️⃣ Add Student
2️⃣ View All Students
3️⃣ Search Student by Roll No
4️⃣ Update Student Marks
5️⃣ Delete Student
6️⃣ Exit
""")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            name = input("Enter Name: ")
            roll_no = input("Enter Roll No: ")
            course = input("Enter Course: ")
            try:
                marks = int(input("Enter Marks: "))
                add_student(name, roll_no, course, marks)
            except ValueError:
                print("❌ Please enter a valid number for marks!")

        elif choice == '2':
            view_students()

        elif choice == '3':
            roll_no = input("Enter Roll No to search: ")
            search_student(roll_no)

        elif choice == '4':
            roll_no = input("Enter Roll No: ")
            try:
                new_marks = int(input("Enter New Marks: "))
                update_marks(roll_no, new_marks)
            except ValueError:
                print("❌ Please enter a valid number for marks!")

        elif choice == '5':
            roll_no = input("Enter Roll No to delete: ")
            delete_student(roll_no)

        elif choice == '6':
            print("👋 Exiting... Goodbye!")
            break

        else:
            print("❌ Invalid choice! Please try again.")

if __name__ == "__main__":
    menu()
