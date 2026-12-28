CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name TEXT
);

CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT
);

CREATE TABLE enrolments (
    student_id INTEGER,
    course_id INTEGER,
    score INTEGER,
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(course_id) REFERENCES courses(course_id)
);

INSERT INTO students VALUES
(1, "Hrutu"),
(2 , "Sudhanshu"),
(3 , "Suryansh"),
(4 , "Rutuja"),
(5 , "Shlok");

INSERT INTO courses VALUES
(101, 'Python'),
(102, 'SQL'),
(103, 'Machine Learning');

INSERT INTO enrolments VALUES
(1, 101, 85),
(2, 101, 95),
(1, 102, 90),
(3, 102, 75),
(4, 103, 88),
(2, 103, 92);

--students with no course
SELECT s.student_id, s.name
FROM students s
LEFT JOIN enrolments e
ON s.student_id = e.student_id
WHERE e.course_id IS NULL;

--top scorer in each course
WITH ranked_students AS (
    SELECT
        c.course_name,
        s.name,
        e.score,
        RANK() OVER (
            PARTITION BY c.course_id
            ORDER BY e.score DESC
        ) AS ranking
    FROM enrolments e
    JOIN students s ON e.student_id = s.student_id
    JOIN courses c ON e.course_id = c.course_id
)
SELECT course_name, name, score
FROM ranked_students
WHERE ranking = 1;
