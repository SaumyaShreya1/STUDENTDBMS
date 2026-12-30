"""Creates SYNTHETIC, deliberately messy student data."""
import random
import pandas as pd

random.seed(42)
courses = ["BCA", "BBA", "BSc"]
subjects = ["Maths", "Statistics", "Programming", "English"]
difficulty = {"Maths": -8, "Statistics": -5, "Programming": -2, "English": 4}
students, scores = [], []
for i in range(1, 301):
    roll = f"R{i:04d}"
    course = random.choice(courses)
    students.append([roll, f"Student {i}", random.choice([course, course.lower(), f" {course} "])])
    ability, habit = random.gauss(62, 9), min(98, max(40, random.gauss(76, 12)))
    for sem in (1, 2, 3, 4):
        for sub in subjects:
            att = round(min(100, max(30, random.gauss(habit, 6))))
            marks = round(min(100, max(0, ability + difficulty[sub] + 0.45 * (att - 75) + random.gauss(0, 8))))
            r = random.random()
            if r < 0.02: marks = None
            elif r < 0.025: marks = 999
            scores.append([roll, sem, sub, marks, att])
scores += random.sample(scores, 40)  # duplicate rows
pd.DataFrame(students, columns=["roll_no", "name", "course"]).to_csv("data/students_raw.csv", index=False)
pd.DataFrame(scores, columns=["roll_no", "semester", "subject", "marks", "attendance"]).to_csv("data/scores_raw.csv", index=False)
