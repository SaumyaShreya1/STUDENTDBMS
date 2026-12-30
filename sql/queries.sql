-- name: course_performance
SELECT s.course, COUNT(DISTINCT s.roll_no) AS students,
       ROUND(AVG(c.marks),1) AS avg_marks,
       ROUND(100.0*SUM(c.marks>=40)/COUNT(c.marks),1) AS pass_pct
FROM students s JOIN scores c USING (roll_no)
GROUP BY s.course ORDER BY avg_marks DESC;

-- name: subject_difficulty
SELECT subject, ROUND(AVG(marks),1) AS avg_marks,
       ROUND(100.0*SUM(marks<40)/COUNT(marks),1) AS fail_pct
FROM scores GROUP BY subject ORDER BY fail_pct DESC;

-- name: attendance_bands
SELECT CASE WHEN attendance<60 THEN '1: below 60'
            WHEN attendance<75 THEN '2: 60-74'
            WHEN attendance<90 THEN '3: 75-89'
            ELSE '4: 90+' END AS band,
       COUNT(marks) AS records, ROUND(AVG(marks),1) AS avg_marks,
       ROUND(100.0*SUM(marks<40)/COUNT(marks),1) AS fail_pct
FROM scores GROUP BY band ORDER BY band;

-- name: semester_trend
WITH t AS (SELECT semester, AVG(marks) AS m FROM scores GROUP BY semester)
SELECT semester, ROUND(m,1) AS avg_marks,
       ROUND(m - LAG(m) OVER (ORDER BY semester),1) AS change
FROM t;

-- name: at_risk_students
SELECT s.roll_no, s.course, ROUND(AVG(c.marks),1) AS avg_marks,
       ROUND(AVG(c.attendance),1) AS avg_attendance
FROM students s JOIN scores c USING (roll_no)
GROUP BY s.roll_no
HAVING AVG(c.marks)<50 AND AVG(c.attendance)<75
ORDER BY avg_marks;

-- name: top3_per_course
WITH a AS (
  SELECT s.course, s.roll_no, AVG(c.marks) AS avg_marks
  FROM students s JOIN scores c USING (roll_no) GROUP BY s.roll_no),
r AS (SELECT *, RANK() OVER (PARTITION BY course ORDER BY avg_marks DESC) AS rnk FROM a)
SELECT course, rnk, roll_no, ROUND(avg_marks,1) AS avg_marks FROM r WHERE rnk<=3;
