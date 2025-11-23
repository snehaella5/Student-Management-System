# test_services.py
from src.models import Student, Course
from src import services, db

def setup_module(module):
    db.initialize_db()

def test_flow():
    sid = services.add_student(Student(None, "R001", "Alice", "a@a.com", "123456"))
    cid = services.add_course(Course(None, "CS101", "Intro", 3))
    eid = services.enroll_student(sid, cid)

    assert isinstance(sid, int)
    assert isinstance(cid, int)
    assert isinstance(eid, int)
