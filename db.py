import sqlite3

PASS_MARK = 40

SCHEMA = """
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY, roll_no TEXT UNIQUE NOT NULL, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY, name TEXT UNIQUE NOT NULL);
CREATE TABLE IF NOT EXISTS marks (
    student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,
    course_id INTEGER NOT NULL REFERENCES courses(id),
    marks INTEGER NOT NULL CHECK (marks BETWEEN 0 AND 100),
    PRIMARY KEY (student_id, course_id));
"""


def connect(path="college.db"):
    conn = sqlite3.connect(path)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.executescript(SCHEMA)
    return conn


def save_marks(conn, roll_no, name, course, marks):
    """Add a student if new, then add or update their marks in a course."""
    roll_no, name, course = roll_no.strip(), name.strip(), course.strip()
    if not (roll_no and name and course):
        raise ValueError("Roll number, name and course are required.")
    if not 0 <= marks <= 100:
        raise ValueError("Marks must be between 0 and 100.")
    with conn:
        conn.execute("INSERT INTO students (roll_no, name) VALUES (?, ?) "
                     "ON CONFLICT(roll_no) DO UPDATE SET name = excluded.name",
                     (roll_no, name))
        conn.execute("INSERT OR IGNORE INTO courses (name) VALUES (?)", (course,))
        conn.execute(
            "INSERT INTO marks (student_id, course_id, marks) "
            "SELECT s.id, c.id, ? FROM students s, courses c "
            "WHERE s.roll_no = ? AND c.name = ? "
            "ON CONFLICT(student_id, course_id) DO UPDATE SET marks = excluded.marks",
            (marks, roll_no, course))


def delete_student(conn, roll_no):
    with conn:
        cur = conn.execute("DELETE FROM students WHERE roll_no = ?", (roll_no.strip(),))
    return cur.rowcount > 0


def records(conn):
    return conn.execute(
        "SELECT s.roll_no, s.name, c.name, m.marks FROM marks m "
        "JOIN students s ON s.id = m.student_id "
        "JOIN courses c ON c.id = m.course_id ORDER BY s.roll_no, c.name").fetchall()


def course_report(conn):
    return conn.execute(
        "SELECT c.name, ROUND(AVG(m.marks), 1), MAX(m.marks), "
        "ROUND(100.0 * SUM(m.marks >= ?) / COUNT(*), 1) "
        "FROM marks m JOIN courses c ON c.id = m.course_id "
        "GROUP BY c.id ORDER BY c.name", (PASS_MARK,)).fetchall()
