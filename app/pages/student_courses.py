import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.student_state import StudentState
from app.states.auth_state import AuthState


def course_card(course: rx.Var, is_registered: bool) -> rx.Component:
    teacher_email = AuthState.teacher_email_map.get(
        course["teacher_id"].to_string(), "N/A"
    )
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    course["name"], class_name="text-lg font-semibold text-gray-800"
                ),
                rx.el.div(
                    f"{course['credits']} Credits",
                    class_name="px-2 py-1 text-xs font-medium text-blue-800 bg-blue-100 rounded-full w-fit",
                ),
                class_name="flex justify-between items-center",
            ),
            rx.el.p(
                f"Course Code: {course['course_code']}",
                class_name="text-sm text-gray-500",
            ),
            rx.el.p(f"Taught by: {teacher_email}", class_name="text-sm text-gray-500"),
            class_name="flex-1",
        ),
        rx.cond(
            is_registered,
            rx.el.button(
                rx.icon("circle_minus", class_name="mr-2 h-4 w-4"),
                "Drop Course",
                on_click=lambda: StudentState.handle_drop_course(course["id"]),
                class_name="flex items-center justify-center px-4 py-2 text-sm font-semibold text-white bg-red-500 rounded-lg hover:bg-red-600 focus:outline-none focus:ring-2 focus:ring-red-500 focus:ring-offset-2 transition-colors",
            ),
            rx.el.button(
                rx.icon("circle_plus", class_name="mr-2 h-4 w-4"),
                "Register",
                on_click=lambda: StudentState.handle_register_course(course["id"]),
                class_name="flex items-center justify-center px-4 py-2 text-sm font-semibold text-white bg-green-500 rounded-lg hover:bg-green-600 focus:outline-none focus:ring-2 focus:ring-green-500 focus:ring-offset-2 transition-colors",
            ),
        ),
        class_name="flex flex-col gap-4 p-4 bg-white border border-gray-200 rounded-lg shadow-sm",
    )


def student_courses_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Course Management", class_name="text-3xl font-bold text-gray-800 mb-8"
            ),
            rx.el.div(
                rx.el.h2(
                    "My Registered Courses",
                    class_name="text-2xl font-semibold text-gray-700 mb-4",
                ),
                rx.cond(
                    StudentState.registered_courses.length() > 0,
                    rx.el.div(
                        rx.foreach(
                            StudentState.registered_courses,
                            lambda c: course_card(c, is_registered=True),
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "You have not registered for any courses yet.",
                            class_name="text-gray-500",
                        ),
                        class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                    ),
                ),
                class_name="mb-10",
            ),
            rx.el.div(
                rx.el.h2(
                    "Available Courses",
                    class_name="text-2xl font-semibold text-gray-700 mb-4",
                ),
                rx.cond(
                    StudentState.available_courses.length() > 0,
                    rx.el.div(
                        rx.foreach(
                            StudentState.available_courses,
                            lambda c: course_card(c, is_registered=False),
                        ),
                        class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "No new courses available for registration.",
                            class_name="text-gray-500",
                        ),
                        class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                    ),
                ),
            ),
        )
    )