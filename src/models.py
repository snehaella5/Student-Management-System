# models.py
from dataclasses import dataclass
from typing import Optional

@dataclass
class Student:
    id: Optional[int]
    roll: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None

@dataclass
class Course:
    id: Optional[int]
    code: str
    title: str
    credits: int = 3
