from typing import TypedDict, Literal


class User(TypedDict):
    id: int
    email: str
    password: str
    role: Literal["student", "teacher"]


class Student(TypedDict):
    user_id: int
    total_fees: float
    fees_paid: float


class Teacher(TypedDict):
    user_id: int
    department: str


class Course(TypedDict):
    id: int
    name: str
    teacher_id: int
    course_code: str
    credits: int


class StudentCourse(TypedDict):
    student_id: int
    course_id: int


class Report(TypedDict):
    id: int
    student_id: int
    course_id: int
    marks: float
    remarks: str


class Timetable(TypedDict):
    id: int
    course_id: int
    day: str
    time: str
    room: str


class Notification(TypedDict):
    id: int
    user_id: int
    message: str
    is_read: bool