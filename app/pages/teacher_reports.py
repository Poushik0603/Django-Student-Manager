import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.teacher_state import TeacherState


def report_form() -> rx.Component:
    return rx.el.div(
        rx.el.h2(
            rx.cond(TeacherState.editing_report_id, "Edit Report", "Create New Report"),
            class_name="text-2xl font-semibold text-gray-700 mb-4",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.div(
                    rx.el.label(
                        "Student",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.select(
                        rx.el.option("Select a student", value="", disabled=True),
                        rx.foreach(
                            TeacherState.my_students,
                            lambda s: rx.el.option(s["email"], value=s["id"]),
                        ),
                        name="student_id",
                        on_change=TeacherState.set_selected_student_id,
                        value=TeacherState.selected_student_id,
                        class_name="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm rounded-md",
                    ),
                    class_name="w-full",
                ),
                rx.el.div(
                    rx.el.label(
                        "Course",
                        class_name="block text-sm font-medium text-gray-700 mb-1",
                    ),
                    rx.el.select(
                        rx.el.option("Select a course", value="", disabled=True),
                        rx.foreach(
                            TeacherState.my_courses,
                            lambda c: rx.el.option(c["name"], value=c["id"]),
                        ),
                        name="course_id",
                        on_change=TeacherState.set_selected_course_id,
                        value=TeacherState.selected_course_id,
                        class_name="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm rounded-md",
                    ),
                    class_name="w-full",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4",
            ),
            rx.el.div(
                rx.el.label(
                    "Marks (0-100)",
                    class_name="block text-sm font-medium text-gray-700 mb-1",
                ),
                rx.el.input(
                    type="number",
                    name="marks",
                    placeholder="Enter marks",
                    class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm",
                    default_value=TeacherState.marks,
                    key=f"marks-input-{TeacherState.editing_report_id}",
                ),
                class_name="mb-4",
            ),
            rx.el.div(
                rx.el.label(
                    "Remarks", class_name="block text-sm font-medium text-gray-700 mb-1"
                ),
                rx.el.textarea(
                    name="remarks",
                    placeholder="Add remarks...",
                    class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm",
                    default_value=TeacherState.remarks,
                    key=f"remarks-input-{TeacherState.editing_report_id}",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                rx.el.button(
                    rx.cond(
                        TeacherState.editing_report_id, "Update Report", "Create Report"
                    ),
                    type="submit",
                    class_name="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500",
                ),
                rx.cond(
                    TeacherState.editing_report_id,
                    rx.el.button(
                        "Cancel Edit",
                        on_click=TeacherState.reset_report_form,
                        class_name="w-full flex justify-center py-2 px-4 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 mt-2",
                    ),
                ),
            ),
            on_submit=TeacherState.handle_report_submit,
            width="100%",
        ),
        class_name="p-6 bg-white border border-gray-200 rounded-lg shadow-sm mb-8",
    )


def report_list_item(report: rx.Var) -> rx.Component:
    student_email = TeacherState.get_student_by_id[report["student_id"].to_string()][
        "email"
    ]
    course_name = TeacherState.get_course_by_id[report["course_id"].to_string()]["name"]
    return rx.el.div(
        rx.el.div(
            rx.el.p(student_email, class_name="font-semibold text-gray-800"),
            rx.el.p(course_name, class_name="text-sm text-gray-500"),
            class_name="flex-1",
        ),
        rx.el.div(
            rx.el.p(f"Marks: {report['marks']}"),
            rx.el.p(
                f"Remarks: {report['remarks']}",
                class_name="text-sm italic text-gray-600",
            ),
            class_name="flex-1",
        ),
        rx.el.button(
            rx.icon("copy", class_name="h-4 w-4 mr-1"),
            "Edit",
            on_click=lambda: TeacherState.edit_report(report),
            class_name="flex items-center px-3 py-1 text-xs font-medium text-blue-600 bg-blue-100 rounded-full hover:bg-blue-200",
        ),
        class_name="flex items-center gap-4 p-4 border-b",
    )


def teacher_reports_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Manage Reports", class_name="text-3xl font-bold text-gray-800 mb-8"
            ),
            report_form(),
            rx.el.div(
                rx.el.h2(
                    "Submitted Reports",
                    class_name="text-2xl font-semibold text-gray-700 mb-4",
                ),
                rx.cond(
                    TeacherState.reports.length() > 0,
                    rx.el.div(
                        rx.foreach(TeacherState.reports, report_list_item),
                        class_name="bg-white border border-gray-200 rounded-lg shadow-sm overflow-hidden",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "No reports have been submitted yet.",
                            class_name="text-gray-500",
                        ),
                        class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                    ),
                ),
            ),
            class_name="max-w-4xl mx-auto",
        )
    )