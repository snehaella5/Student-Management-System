# ui.py
from .services import (
    add_student, list_students, update_student, delete_student,
    add_course, list_courses, delete_course,
    enroll_student, unenroll_student, list_enrollments_for_student,
    search_students_by_name
)
from .validators import *
from .models import Student, Course
from .utils import print_table

# ------------ STUDENT MENU ------------

def prompt_student(existing=None):
    if existing:
        print("Press Enter to keep existing value.\n")

    roll = input(f"Roll [{existing['roll'] if existing else ''}]: ") or (existing['roll'] if existing else "")
    name = input(f"Name [{existing['name'] if existing else ''}]: ") or (existing['name'] if existing else "")
    email = input(f"Email [{existing['email'] if existing else ''}]: ") or (existing['email'] if existing else "")
    phone = input(f"Phone [{existing['phone'] if existing else ''}]: ") or (existing['phone'] if existing else "")

    return roll, name, email, phone


def student_menu():
    while True:
        print("\n==== STUDENT MENU ====")
        print("1. Add")
        print("2. Edit")
        print("3. Delete")
        print("4. List")
        print("5. Search")
        print("6. Enrollments")
        print("0. Back")

        ch = input("Choose: ")

        if ch == "1":
            roll, name, email, phone = prompt_student()
            sid = add_student(Student(None, roll, name, email, phone))
            print(f"Student added with id {sid}")

        elif ch == "2":
            sid = input("Student ID: ")
            if not sid.isdigit():
                print("Invalid ID")
                continue
            existing = list(filter(lambda s: s["id"] == int(sid), list_students()))
            if not existing:
                print("Not found.")
                continue
            existing = existing[0]
            roll, name, email, phone = prompt_student(existing)
            update_student(Student(existing["id"], roll, name, email, phone))
            print("Updated.")

        elif ch == "3":
            sid = input("Student ID: ")
            if sid.isdigit():
                delete_student(int(sid))
                print("Deleted.")

        elif ch == "4":
            print_table(list_students(), ["id", "roll", "name", "email", "phone"])

        elif ch == "5":
            q = input("Name contains: ")
            print_table(search_students_by_name(q), ["id", "roll", "name", "email", "phone"])

        elif ch == "6":
            sid = input("Student ID: ")
            print_table(
                list_enrollments_for_student(int(sid)),
                ["enrollment_id", "code", "title", "credits", "enrolled_on"]
            )

        elif ch == "0":
            break

        else:
            print("Invalid choice.")

# ------------ COURSE MENU ------------

def course_menu():
    while True:
        print("\n==== COURSE MENU ====")
        print("1. Add")
        print("2. Delete")
        print("3. List")
        print("0. Back")

        ch = input("Choose: ")

        if ch == "1":
            code = input("Course code: ").upper()
            title = input("Title: ")
            credits = input("Credits (default 3): ") or "3"
            cid = add_course(Course(None, code, title, int(credits)))
            print(f"Added course id {cid}")

        elif ch == "2":
            cid = input("Course ID: ")
            if cid.isdigit():
                delete_course(int(cid))
                print("Deleted.")

        elif ch == "3":
            print_table(list_courses(), ["id", "code", "title", "credits"])

        elif ch == "0":
            break

        else:
            print("Invalid choice.")

# ------------ ENROLLMENT MENU ------------

def enrollment_menu():
    while True:
        print("\n==== ENROLLMENT MENU ====")
        print("1. Enroll student")
        print("2. Unenroll student")
        print("0. Back")

        ch = input("Choose: ")

        if ch == "1":
            sid = int(input("Student ID: "))
            cid = int(input("Course ID: "))
            eid = enroll_student(sid, cid)
            print("Enrolled ID:", eid)

        elif ch == "2":
            sid = int(input("Student ID: "))
            cid = int(input("Course ID: "))
            unenroll_student(sid, cid)
            print("Unenrolled.")

        elif ch == "0":
            break

        else:
            print("Invalid choice.")


# ------------ MAIN MENU ------------

def main_menu():
    while True:
        print("\n==== MAIN MENU ====")
        print("1. Students")
        print("2. Courses")
        print("3. Enrollments")
        print("0. Exit")

        ch = input("Choose: ")

        if ch == "1":
            student_menu()
        elif ch == "2":
            course_menu()
        elif ch == "3":
            enrollment_menu()
        elif ch == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid.")
