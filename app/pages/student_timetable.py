import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.student_state import StudentState


def timetable_entry(entry: rx.Var) -> rx.Component:
    course = StudentState.get_course_by_id[entry["course_id"]]
    return rx.el.tr(
        rx.el.td(
            rx.el.div(
                rx.el.p(course["name"], class_name="font-semibold text-gray-800"),
                rx.el.p(course["course_code"], class_name="text-sm text-gray-500"),
            ),
            class_name="px-6 py-4 whitespace-nowrap",
        ),
        rx.el.td(entry["day"], class_name="px-6 py-4 whitespace-nowrap"),
        rx.el.td(entry["time"], class_name="px-6 py-4 whitespace-nowrap"),
        rx.el.td(entry["room"], class_name="px-6 py-4 whitespace-nowrap"),
    )


def student_timetable_page() -> rx.Component:
    days = ["All", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Class Timetable", class_name="text-3xl font-bold text-gray-800 mb-6"
            ),
            rx.el.div(
                rx.el.div(
                    rx.foreach(
                        days,
                        lambda day: rx.el.button(
                            day,
                            on_click=lambda: StudentState.set_timetable_filter(day),
                            class_name=rx.cond(
                                StudentState.timetable_filter == day,
                                "px-4 py-2 text-sm font-semibold text-white bg-blue-600 rounded-md",
                                "px-4 py-2 text-sm font-medium text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300",
                            ),
                        ),
                    ),
                    class_name="flex flex-wrap items-center gap-2 mb-4",
                ),
                rx.el.div(
                    rx.cond(
                        StudentState.filtered_timetables.length() > 0,
                        rx.el.table(
                            rx.el.thead(
                                rx.el.tr(
                                    rx.el.th(
                                        "Course",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Day",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Time",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                    rx.el.th(
                                        "Room",
                                        class_name="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider",
                                    ),
                                ),
                                class_name="bg-gray-50",
                            ),
                            rx.el.tbody(
                                rx.foreach(
                                    StudentState.filtered_timetables, timetable_entry
                                ),
                                class_name="bg-white divide-y divide-gray-200",
                            ),
                            class_name="min-w-full divide-y divide-gray-200",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No classes scheduled for the selected day.",
                                class_name="text-gray-500",
                            ),
                            class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                        ),
                    ),
                    class_name="shadow overflow-hidden border-b border-gray-200 sm:rounded-lg",
                ),
                class_name="max-w-6xl mx-auto",
            ),
        )
    )