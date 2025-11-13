import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.student_state import StudentState


def get_grade_color(grade: rx.Var[str]) -> rx.Var[str]:
    return rx.match(
        grade,
        (
            "A",
            "flex items-center justify-center h-16 w-16 rounded-full bg-green-100 text-green-800",
        ),
        (
            "B",
            "flex items-center justify-center h-16 w-16 rounded-full bg-blue-100 text-blue-800",
        ),
        (
            "C",
            "flex items-center justify-center h-16 w-16 rounded-full bg-yellow-100 text-yellow-800",
        ),
        (
            "D",
            "flex items-center justify-center h-16 w-16 rounded-full bg-orange-100 text-orange-800",
        ),
        (
            "F",
            "flex items-center justify-center h-16 w-16 rounded-full bg-red-100 text-red-800",
        ),
        "flex items-center justify-center h-16 w-16 rounded-full bg-gray-100 text-gray-800",
    )


def report_card_item(report: rx.Var) -> rx.Component:
    course = StudentState.get_course_by_id[report["course_id"]]
    grade = StudentState.grades[report["id"]]
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    course["name"], class_name="text-lg font-semibold text-gray-800"
                ),
                rx.el.p(
                    f"Course Code: {course['course_code']}",
                    class_name="text-sm text-gray-500",
                ),
            ),
            rx.el.div(
                rx.el.p(grade, class_name="font-bold text-2xl"),
                class_name=get_grade_color(grade),
            ),
            class_name="flex items-center justify-between p-4 border-b",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p("Marks", class_name="text-sm font-medium text-gray-500"),
                rx.el.p(
                    report["marks"].to_string(), class_name="text-lg font-semibold"
                ),
                class_name="text-center",
            ),
            rx.el.div(
                rx.el.p("Remarks", class_name="text-sm font-medium text-gray-500"),
                rx.el.p(
                    report["remarks"], class_name="text-lg font-semibold text-gray-700"
                ),
                class_name="text-center",
            ),
            class_name="grid grid-cols-2 gap-4 p-4 bg-gray-50",
        ),
        class_name="bg-white border border-gray-200 rounded-lg shadow-sm overflow-hidden",
    )


def student_reports_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Report Cards", class_name="text-3xl font-bold text-gray-800 mb-8"
            ),
            rx.cond(
                StudentState.reports.length() > 0,
                rx.el.div(
                    rx.foreach(StudentState.reports, report_card_item),
                    class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                ),
                rx.el.div(
                    rx.el.p(
                        "No report cards are available yet.", class_name="text-gray-500"
                    ),
                    class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                ),
            ),
            class_name="max-w-5xl mx-auto",
        )
    )