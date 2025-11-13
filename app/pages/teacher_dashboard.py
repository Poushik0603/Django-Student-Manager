import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.auth_state import AuthState
from app.states.teacher_state import TeacherState


def stat_card(
    title: str, value: rx.Var[str], icon: str, color_class: str
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color_class}"),
            class_name="p-3 rounded-lg bg-gray-100",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-2xl font-semibold text-gray-800"),
        ),
        class_name="flex items-center gap-4 p-4 bg-white border border-gray-200 rounded-lg shadow-sm",
    )


def course_summary_card(course: rx.Var) -> rx.Component:
    student_count = TeacherState.get_student_count_for_course[course["id"]]
    return rx.el.div(
        rx.el.h3(course["name"], class_name="font-semibold text-gray-800"),
        rx.el.p(f"Code: {course['course_code']}", class_name="text-sm text-gray-500"),
        rx.el.div(
            rx.icon("users", class_name="h-4 w-4 text-gray-500"),
            rx.el.p(f"{student_count} students enrolled"),
            class_name="flex items-center gap-2 text-sm mt-2",
        ),
        class_name="p-4 bg-white border border-gray-200 rounded-lg shadow-sm",
    )


def teacher_dashboard_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Teacher Dashboard", class_name="text-3xl font-bold text-gray-800"
                ),
                rx.el.p(
                    "Welcome back, ",
                    rx.cond(
                        AuthState.current_user != None,
                        AuthState.current_user["email"],
                        "Teacher",
                    ),
                    class_name="text-gray-600 mt-1",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                stat_card(
                    "Total Courses",
                    TeacherState.my_courses.length().to_string(),
                    "book-open",
                    "text-blue-600",
                ),
                stat_card(
                    "Total Students",
                    TeacherState.total_students.to_string(),
                    "users",
                    "text-green-600",
                ),
                stat_card(
                    "Reports Filed",
                    TeacherState.total_reports_filed.to_string(),
                    "file-text",
                    "text-purple-600",
                ),
                stat_card(
                    "Pending Reports",
                    TeacherState.pending_reports.to_string(),
                    "file_clock",
                    "text-red-600",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8",
            ),
            rx.el.div(
                rx.el.h2(
                    "My Courses", class_name="text-2xl font-semibold text-gray-700 mb-4"
                ),
                rx.cond(
                    TeacherState.my_courses.length() > 0,
                    rx.el.div(
                        rx.foreach(TeacherState.my_courses, course_summary_card),
                        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "You are not assigned to any courses yet.",
                            class_name="text-gray-500",
                        ),
                        class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                    ),
                ),
            ),
        )
    )