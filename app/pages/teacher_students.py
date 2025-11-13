import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.teacher_state import TeacherState


def student_table_row(student: rx.Var) -> rx.Component:
    return rx.el.tr(
        rx.el.td(
            student["email"],
            class_name="px-6 py-4 whitespace-nowrap text-sm font-medium text-gray-900",
        ),
        rx.el.td(
            rx.el.span(
                student["role"].capitalize(),
                class_name="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800",
            ),
            class_name="px-6 py-4 whitespace-nowrap text-sm text-gray-500",
        ),
    )


def teacher_students_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1("My Students", class_name="text-3xl font-bold text-gray-800 mb-6"),
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Filter by Course:",
                        class_name="text-sm font-medium text-gray-700",
                    ),
                    rx.el.select(
                        rx.el.option("All Courses", value="all"),
                        rx.foreach(
                            TeacherState.my_courses,
                            lambda c: rx.el.option(c["name"], value=c["id"]),
                        ),
                        on_change=TeacherState.set_student_filter,
                        value=TeacherState.student_filter_course_id,
                        class_name="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm rounded-md",
                    ),
                    class_name="max-w-xs w-full",
                ),
                class_name="flex justify-end mb-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.cond(
                        TeacherState.filtered_students.length() > 0,
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "Email",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Role",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                ),
                                class_name="bg-gray-50",
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    TeacherState.filtered_students, student_table_row
                                ),
                                class_name="bg-white divide-y divide-gray-200",
                            ),
                            class_name="min-w-full divide-y divide-gray-200",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No students match the current filter.",
                                class_name="text-gray-500",
                            ),
                            class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                        ),
                    ),
                    class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg",
                )
            ),
            class_name="max-w-6xl mx-auto",
        )
    )