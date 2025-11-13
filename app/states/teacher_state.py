import reflex as rx
from typing import cast
from app.models import Teacher, Report, Course, Student, User
from app.states.auth_state import DUMMY_TEACHERS, DUMMY_USERS, DUMMY_STUDENTS
from app.states.student_state import DUMMY_COURSES, DUMMY_STUDENT_COURSES, DUMMY_REPORTS


class TeacherState(rx.State):
    current_user: User | None = None
    teacher_details: Teacher | None = None
    my_students: list[User] = []
    my_courses: list[Course] = []
    reports: list[Report] = []
    student_filter_course_id: str = "all"
    selected_student_id: str = ""
    selected_course_id: str = ""
    marks: str = ""
    remarks: str = ""
    editing_report_id: int | None = None

    @rx.event
    async def get_teacher_data(self):
        from app.states.auth_state import AuthState

        auth_state = await self.get_state(AuthState)
        if auth_state.current_user and auth_state.is_teacher:
            teacher_user_id = auth_state.current_user["id"]
            self.teacher_details = next(
                (t for t in DUMMY_TEACHERS if t["user_id"] == teacher_user_id), None
            )
            self.my_courses = [
                c for c in DUMMY_COURSES if c["teacher_id"] == teacher_user_id
            ]
            my_course_ids = {c["id"] for c in self.my_courses}
            student_ids_in_my_courses = {
                sc["student_id"]
                for sc in DUMMY_STUDENT_COURSES
                if sc["course_id"] in my_course_ids
            }
            self.my_students = [
                u for u in DUMMY_USERS if u["id"] in student_ids_in_my_courses
            ]
            self.reports = [r for r in DUMMY_REPORTS if r["course_id"] in my_course_ids]

    @rx.var
    def get_student_count_for_course(self) -> dict[int, int]:
        counts = {course["id"]: 0 for course in self.my_courses}
        for sc in DUMMY_STUDENT_COURSES:
            if sc["course_id"] in counts:
                counts[sc["course_id"]] += 1
        return counts

    @rx.var
    def total_students(self) -> int:
        return len(self.my_students)

    @rx.var
    def total_reports_filed(self) -> int:
        return len(self.reports)

    @rx.var
    def pending_reports(self) -> int:
        filed_reports = {(r["student_id"], r["course_id"]) for r in self.reports}
        total_possible_reports = sum(self.get_student_count_for_course.values())
        return total_possible_reports - len(filed_reports)

    @rx.var
    def filtered_students(self) -> list[User]:
        if self.student_filter_course_id == "all":
            return self.my_students
        course_id = int(self.student_filter_course_id)
        student_ids_in_course = {
            sc["student_id"]
            for sc in DUMMY_STUDENT_COURSES
            if sc["course_id"] == course_id
        }
        return [u for u in self.my_students if u["id"] in student_ids_in_course]

    @rx.event
    def set_student_filter(self, course_id: str):
        self.student_filter_course_id = course_id

    @rx.var
    def get_student_by_id(self) -> dict[int, User]:
        return {u["id"]: u for u in DUMMY_USERS}

    @rx.var
    def get_course_by_id(self) -> dict[int, Course]:
        return {c["id"]: c for c in DUMMY_COURSES}

    @rx.var
    def get_students_for_course(self) -> dict[str, list[User]]:
        students_by_course = {str(c["id"]): [] for c in self.my_courses}
        for sc in DUMMY_STUDENT_COURSES:
            course_id_str = str(sc["course_id"])
            if course_id_str in students_by_course:
                student = next(
                    (u for u in self.my_students if u["id"] == sc["student_id"]), None
                )
                if student:
                    students_by_course[course_id_str].append(student)
        return students_by_course

    @rx.event
    def handle_report_submit(self, form_data: dict):
        student_id_str = form_data.get("student_id")
        course_id_str = form_data.get("course_id")
        marks_str = form_data.get("marks")
        remarks_str = form_data.get("remarks", "")
        self.selected_student_id = (
            student_id_str if student_id_str is not None else self.selected_student_id
        )
        self.selected_course_id = (
            course_id_str if course_id_str is not None else self.selected_course_id
        )
        if not student_id_str or not course_id_str or (not marks_str):
            return rx.toast.error("Student, Course, and Marks are required.")
        student_id = int(student_id_str)
        course_id = int(course_id_str)
        marks = float(marks_str)
        self.marks = marks_str
        self.remarks = remarks_str
        if self.editing_report_id is not None:
            for i, report in enumerate(self.reports):
                if report["id"] == self.editing_report_id:
                    self.reports[i]["marks"] = marks
                    self.reports[i]["remarks"] = self.remarks
                    DUMMY_REPORTS[DUMMY_REPORTS.index(report)] = self.reports[i]
                    break
            yield rx.toast.success("Report updated successfully!")
        else:
            existing_report = next(
                (
                    r
                    for r in self.reports
                    if r["student_id"] == student_id and r["course_id"] == course_id
                ),
                None,
            )
            if existing_report:
                return rx.toast.error(
                    "A report for this student and course already exists."
                )
            new_report: Report = {
                "id": len(DUMMY_REPORTS) + 1,
                "student_id": student_id,
                "course_id": course_id,
                "marks": marks,
                "remarks": self.remarks,
            }
            DUMMY_REPORTS.append(new_report)
            self.reports.append(new_report)
            yield rx.toast.success("Report created successfully!")
        yield TeacherState.reset_report_form

    @rx.event
    def edit_report(self, report: Report):
        self.editing_report_id = report["id"]
        self.selected_student_id = str(report["student_id"])
        self.selected_course_id = str(report["course_id"])
        self.marks = str(report["marks"])
        self.remarks = report["remarks"]

    @rx.event
    def reset_report_form(self):
        self.selected_student_id = ""
        self.selected_course_id = ""
        self.marks = ""
        self.remarks = ""
        self.editing_report_id = None