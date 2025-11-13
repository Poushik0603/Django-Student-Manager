import reflex as rx
from typing import cast
from app.models import Student, Course, StudentCourse, Report, Timetable, Notification
from app.states.auth_state import AuthState, DUMMY_STUDENTS

DUMMY_COURSES: list[Course] = [
    {
        "id": 101,
        "name": "Introduction to Python",
        "teacher_id": 1,
        "course_code": "CS101",
        "credits": 3,
    },
    {
        "id": 102,
        "name": "Data Structures and Algorithms",
        "teacher_id": 1,
        "course_code": "CS201",
        "credits": 4,
    },
    {
        "id": 103,
        "name": "Web Development with Reflex",
        "teacher_id": 1,
        "course_code": "CS301",
        "credits": 3,
    },
]
DUMMY_STUDENT_COURSES: list[StudentCourse] = [
    {"student_id": 2, "course_id": 101},
    {"student_id": 2, "course_id": 102},
]
DUMMY_REPORTS: list[Report] = [
    {
        "id": 1,
        "student_id": 2,
        "course_id": 101,
        "marks": 88.0,
        "remarks": "Good progress.",
    },
    {
        "id": 2,
        "student_id": 2,
        "course_id": 102,
        "marks": 92.0,
        "remarks": "Excellent work!",
    },
]
DUMMY_TIMETABLES: list[Timetable] = [
    {
        "id": 1,
        "course_id": 101,
        "day": "Monday",
        "time": "10:00 - 11:30",
        "room": "A-101",
    },
    {
        "id": 2,
        "course_id": 102,
        "day": "Wednesday",
        "time": "13:00 - 14:30",
        "room": "B-203",
    },
    {
        "id": 3,
        "course_id": 103,
        "day": "Friday",
        "time": "09:00 - 10:30",
        "room": "C-Lab",
    },
]
DUMMY_NOTIFICATIONS: list[Notification] = [
    {
        "id": 1,
        "user_id": 2,
        "message": "Fee reminder: Please pay your outstanding fees.",
        "is_read": False,
    },
    {
        "id": 2,
        "user_id": 2,
        "message": "Mid-term exams are scheduled for next week.",
        "is_read": True,
    },
    {
        "id": 3,
        "user_id": 2,
        "message": "CS101 class cancelled for tomorrow.",
        "is_read": False,
    },
]


class StudentState(rx.State):
    student_details: Student = {"user_id": 0, "total_fees": 0, "fees_paid": 0}
    student_courses: list[int] = []
    reports: list[Report] = []
    notifications: list[Notification] = []
    timetables: list[Timetable] = []
    notification_filter: str = "all"
    timetable_filter: str = "All"

    @rx.event
    async def get_student_data(self):
        auth_state = await self.get_state(AuthState)
        if auth_state.current_user:
            user_id = auth_state.current_user["id"]
            student_data = next(
                (s for s in DUMMY_STUDENTS if s["user_id"] == user_id), None
            )
            if student_data:
                self.student_details = student_data
            self.student_courses = [
                sc["course_id"]
                for sc in DUMMY_STUDENT_COURSES
                if sc["student_id"] == user_id
            ]
            self.reports = [r for r in DUMMY_REPORTS if r["student_id"] == user_id]
            self.notifications = [
                n for n in DUMMY_NOTIFICATIONS if n["user_id"] == user_id
            ]
            self.timetables = [
                t for t in DUMMY_TIMETABLES if t["course_id"] in self.student_courses
            ]

    @rx.var
    def fee_balance(self) -> float:
        return self.student_details["total_fees"] - self.student_details["fees_paid"]

    @rx.var
    def payment_status(self) -> str:
        if self.student_details["fees_paid"] >= self.student_details["total_fees"]:
            return "Paid in Full"
        elif self.student_details["fees_paid"] > 0:
            return "Partially Paid"
        else:
            return "Unpaid"

    @rx.event
    def handle_pay_fees(self):
        if self.student_details["user_id"] != 0:
            amount_to_pay = self.fee_balance
            if amount_to_pay > 0:
                self.student_details["fees_paid"] += amount_to_pay
                for i, student in enumerate(DUMMY_STUDENTS):
                    if student["user_id"] == self.student_details["user_id"]:
                        DUMMY_STUDENTS[i] = self.student_details
                        break
                yield rx.toast.success(f"Successfully paid ${amount_to_pay:.2f}")
            else:
                yield rx.toast.info("No outstanding balance to pay.")

    @rx.var
    def available_courses(self) -> list[Course]:
        return [c for c in DUMMY_COURSES if c["id"] not in self.student_courses]

    @rx.var
    def registered_courses(self) -> list[Course]:
        return [c for c in DUMMY_COURSES if c["id"] in self.student_courses]

    @rx.event
    def handle_register_course(self, course_id: int):
        if self.student_details["user_id"] != 0:
            if course_id not in self.student_courses:
                self.student_courses.append(course_id)
                DUMMY_STUDENT_COURSES.append(
                    {
                        "student_id": self.student_details["user_id"],
                        "course_id": course_id,
                    }
                )
                yield rx.toast.success("Course registered successfully!")
            else:
                yield rx.toast.error("Course already registered.")

    @rx.event
    def handle_drop_course(self, course_id: int):
        if self.student_details["user_id"] != 0:
            if course_id in self.student_courses:
                self.student_courses.remove(course_id)
                DUMMY_STUDENT_COURSES[:] = [
                    sc
                    for sc in DUMMY_STUDENT_COURSES
                    if not (
                        sc["student_id"] == self.student_details["user_id"]
                        and sc["course_id"] == course_id
                    )
                ]
                yield rx.toast.info("Course dropped.")
            else:
                yield rx.toast.error("Course not found in your registration.")

    @rx.var
    def get_course_by_id(self) -> dict[int, Course]:
        return {c["id"]: c for c in DUMMY_COURSES}

    @rx.var
    def grades(self) -> dict[int, str]:
        grades = {}
        for report in self.reports:
            marks = report["marks"]
            if marks >= 90:
                grade = "A"
            elif marks >= 80:
                grade = "B"
            elif marks >= 70:
                grade = "C"
            elif marks >= 60:
                grade = "D"
            else:
                grade = "F"
            grades[report["id"]] = grade
        return grades

    @rx.var
    def filtered_timetables(self) -> list[Timetable]:
        if self.timetable_filter == "All":
            return self.timetables
        return [t for t in self.timetables if t["day"] == self.timetable_filter]

    @rx.event
    def set_timetable_filter(self, day: str):
        self.timetable_filter = day

    @rx.var
    def filtered_notifications(self) -> list[Notification]:
        if self.notification_filter == "all":
            return self.notifications
        elif self.notification_filter == "read":
            return [n for n in self.notifications if n["is_read"]]
        else:
            return [n for n in self.notifications if not n["is_read"]]

    @rx.event
    def set_notification_filter(self, status: str):
        self.notification_filter = status

    @rx.event
    def mark_notification_as_read(self, notification_id: int):
        for i, n in enumerate(self.notifications):
            if n["id"] == notification_id:
                self.notifications[i]["is_read"] = True
                break
        for i, n in enumerate(DUMMY_NOTIFICATIONS):
            if n["id"] == notification_id:
                DUMMY_NOTIFICATIONS[i]["is_read"] = True
                break