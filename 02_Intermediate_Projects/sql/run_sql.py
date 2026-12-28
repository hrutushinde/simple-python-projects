
import sqlite3

# Connect to database
db = sqlite3.connect("students.db")

# Read SQL file
with open("joins_practice.sql", "r") as file:
    sql_commands = file.read()

# Execute SQL commands
db.executescript(sql_commands)

db.commit()

print("SQL commands executed successfully!")

# Display students without courses
print("\nStudents without courses:")
for row in db.execute("""
    SELECT s.student_id, s.name
    FROM students s
    LEFT JOIN enrolments e
    ON s.student_id = e.student_id
    WHERE e.course_id IS NULL
"""):
    print(row)

# Display top scorer in each course
print("\nTop scorers:")
for row in db.execute("""
    WITH ranked_students AS (
        SELECT c.course_name, s.name, e.score,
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
    WHERE ranking = 1
"""):
    print(row)

db.close()
