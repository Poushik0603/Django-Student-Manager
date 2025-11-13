import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.teacher_state import TeacherState


def student_list_item(student: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.p(student["email"], class_name="text-sm font-medium text-gray-700"),
        class_name="flex items-center justify-between p-2 hover:bg-gray-50 rounded-md",
    )


def course_details_card(course: rx.Var) -> rx.Component:
    students_in_course = rx.cond(
        TeacherState.student_filter_course_id == "all",
        TeacherState.my_students,
        TeacherState.get_students_for_course[course["id"].to_string()],
    )
    return rx.el.details(
        rx.el.summary(
            rx.el.div(
                rx.el.h3(
                    course["name"], class_name="text-lg font-semibold text-gray-800"
                ),
                rx.el.p(
                    f"{TeacherState.get_student_count_for_course[course['id']]} students enrolled",
                    class_name="text-sm text-gray-500",
                ),
            ),
            rx.icon(
                "chevron_down", class_name="group-open:rotate-180 transition-transform"
            ),
            class_name="flex items-center justify-between w-full p-4 cursor-pointer list-none group",
            on_click=lambda: TeacherState.set_student_filter(course["id"].to_string()),
        ),
        rx.el.div(
            rx.el.h4(
                "Enrolled Students", class_name="font-semibold text-gray-600 mb-2 px-4"
            ),
            rx.el.div(
                rx.foreach(students_in_course, student_list_item),
                class_name="flex flex-col gap-1 p-2 bg-gray-50 border-t",
            ),
        ),
        class_name="bg-white border border-gray-200 rounded-lg shadow-sm overflow-hidden",
    )


def teacher_courses_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1("My Courses", class_name="text-3xl font-bold text-gray-800 mb-8"),
            rx.cond(
                TeacherState.my_courses.length() > 0,
                rx.el.div(
                    rx.foreach(TeacherState.my_courses, course_details_card),
                    class_name="flex flex-col gap-4",
                ),
                rx.el.div(
                    rx.el.p(
                        "You are not assigned to any courses.",
                        class_name="text-gray-500",
                    ),
                    class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                ),
            ),
            class_name="max-w-4xl mx-auto",
        )
    )