# Student Management System (SMS)

## Overview
A command-line Student Management System built in Python to manage students, courses, and enrollments. This project demonstrates CRUD operations, database handling, and modular Python programming for first-semester B.Tech students.

## Features
- Add, edit, delete, and list students
- Add, delete, and list courses
- Enroll and unenroll students in courses
- Search students by name
- View all enrollments for a student
- Simple CLI interface with menu-driven navigation

## Technologies / Tools Used
- Python 3.x
- SQLite3 (for database)
- VS Code (IDE)
- Git & GitHub (version control)

## Project Structure

student-management-system/
├── src/
│ ├── main.py
│ ├── ui.py
│ ├── services.py
│ ├── db.py
│ ├── models.py
│ ├── validators.py
│ ├── utils.py
│ ├── config.py
│ └── logger.py
├── data/ (contains sms.db)
├── tests/
│ └── test_services.py
├── README.md
├── statement.md
├── project_report.md
└── .gitignore


## Steps to Run
1. Clone or download the repository.
2. Navigate to project folder:
   ```bash
   cd student-task-manager

Run the program:

python -m src.main


Follow the menu to manage students, courses, and enrollments.

Testing

If you want to run tests:

pytest -q

## Screenshots

### Main Menu
![Main Menu](data/screenshots/main_menu.png)

### Course Menu
![Course Menu](data/screenshots/course_menu.png)

### Output Table
![Output Table](data/screenshots/output_table.png)

### Student Menu
![Student Menu](data/screenshots/student_menu.png)

### Enrollments Menu
![Enrollments Menu](data/screenshots/enrollment_menu.png)
