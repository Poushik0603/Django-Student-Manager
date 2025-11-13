import reflex as rx
from app.pages.login import login_page
from app.pages.signup import signup_page
from app.pages.student_dashboard import student_dashboard_page
from app.pages.teacher_dashboard import teacher_dashboard_page
from app.pages.teacher_courses import teacher_courses_page
from app.pages.teacher_students import teacher_students_page
from app.pages.teacher_reports import teacher_reports_page
from app.pages.student_fees import student_fees_page
from app.pages.student_courses import student_courses_page
from app.pages.student_timetable import student_timetable_page
from app.pages.student_notifications import student_notifications_page
from app.pages.student_reports import student_reports_page
from app.states.auth_state import AuthState
from app.states.student_state import StudentState
from app.states.teacher_state import TeacherState

app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(login_page, route="/", on_load=AuthState.check_login)
app.add_page(signup_page, route="/signup")
app.add_page(
    student_dashboard_page,
    route="/student/dashboard",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    teacher_dashboard_page,
    route="/teacher/dashboard",
    on_load=[AuthState.check_login, TeacherState.get_teacher_data],
)
app.add_page(
    student_fees_page,
    route="/student/fees",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    student_courses_page,
    route="/student/courses",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    student_timetable_page,
    route="/student/timetable",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    student_notifications_page,
    route="/student/notifications",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    student_reports_page,
    route="/student/reports",
    on_load=[AuthState.check_login, StudentState.get_student_data],
)
app.add_page(
    teacher_courses_page,
    route="/teacher/courses",
    on_load=[AuthState.check_login, TeacherState.get_teacher_data],
)
app.add_page(
    teacher_students_page,
    route="/teacher/students",
    on_load=[AuthState.check_login, TeacherState.get_teacher_data],
)
app.add_page(
    teacher_reports_page,
    route="/teacher/reports",
    on_load=[AuthState.check_login, TeacherState.get_teacher_data],
)