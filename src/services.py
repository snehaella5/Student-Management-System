# services.py
from .db import get_connection
from .models import Student, Course
from .logger import logger

# ----------------- STUDENTS -----------------

def add_student(student: Student) -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO students (roll, name, email, phone) VALUES (?, ?, ?, ?)",
            (student.roll, student.name, student.email, student.phone)
        )
        conn.commit()
        logger.info("Added student")
        return cur.lastrowid

def list_students():
    with get_connection() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM students ORDER BY name")]

def get_student_by_id(id_):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM students WHERE id=?", (id_,))
        row = cur.fetchone()
        return dict(row) if row else None

def update_student(student: Student):
    with get_connection() as conn:
        conn.execute(
            "UPDATE students SET roll=?, name=?, email=?, phone=? WHERE id=?",
            (student.roll, student.name, student.email, student.phone, student.id)
        )
        conn.commit()

def delete_student(id_):
    with get_connection() as conn:
        conn.execute("DELETE FROM students WHERE id=?", (id_,))
        conn.commit()

def search_students_by_name(name):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM students WHERE name LIKE ?", ("%" + name + "%",))
        return [dict(r) for r in cur.fetchall()]

# ----------------- COURSES -----------------

def add_course(course: Course) -> int:
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO courses (code, title, credits) VALUES (?, ?, ?)",
            (course.code, course.title, course.credits)
        )
        conn.commit()
        return cur.lastrowid

def list_courses():
    with get_connection() as conn:
        return [dict(r) for r in conn.execute("SELECT * FROM courses ORDER BY code")]

def delete_course(id_):
    with get_connection() as conn:
        conn.execute("DELETE FROM courses WHERE id=?", (id_,))
        conn.commit()

# ----------------- ENROLLMENTS -----------------

def enroll_student(student_id, course_id):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)",
            (student_id, course_id)
        )
        conn.commit()
        return cur.lastrowid

def unenroll_student(student_id, course_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM enrollments WHERE student_id=? AND course_id=?",
            (student_id, course_id)
        )
        conn.commit()

def list_enrollments_for_student(student_id):
    with get_connection() as conn:
        cur = conn.cursor()
        cur.execute(
            """SELECT e.id AS enrollment_id, c.code, c.title, c.credits, e.enrolled_on
               FROM enrollments e
               JOIN courses c ON c.id = e.course_id
               WHERE e.student_id=?""",
            (student_id,)
        )
        return [dict(r) for r in cur.fetchall()]
