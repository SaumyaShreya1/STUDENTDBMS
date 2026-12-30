DROP TABLE IF EXISTS scores;
DROP TABLE IF EXISTS students;
CREATE TABLE students (
  roll_no TEXT PRIMARY KEY,
  name    TEXT NOT NULL,
  course  TEXT NOT NULL
);
CREATE TABLE scores (
  roll_no    TEXT NOT NULL REFERENCES students(roll_no),
  semester   INTEGER NOT NULL,
  subject    TEXT NOT NULL,
  marks      INTEGER CHECK (marks BETWEEN 0 AND 100),
  attendance INTEGER NOT NULL CHECK (attendance BETWEEN 0 AND 100),
  PRIMARY KEY (roll_no, semester, subject)
);
