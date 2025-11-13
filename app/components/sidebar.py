import reflex as rx
from app.states.auth_state import AuthState

STUDENT_NAV = [
    {"name": "Dashboard", "href": "/student/dashboard", "icon": "layout-dashboard"},
    {"name": "Courses", "href": "/student/courses", "icon": "book-open"},
    {"name": "Fees", "href": "/student/fees", "icon": "dollar-sign"},
    {"name": "Timetable", "href": "/student/timetable", "icon": "calendar"},
    {"name": "Report Card", "href": "/student/reports", "icon": "file-text"},
    {"name": "Notifications", "href": "/student/notifications", "icon": "bell"},
]
TEACHER_NAV = [
    {"name": "Dashboard", "href": "/teacher/dashboard", "icon": "layout-dashboard"},
    {"name": "My Courses", "href": "/teacher/courses", "icon": "book-open"},
    {"name": "Students", "href": "/teacher/students", "icon": "users"},
    {"name": "Reports", "href": "/teacher/reports", "icon": "file-text"},
]


def nav_item(item: dict[str, str], current_path: str) -> rx.Component:
    is_active = item["href"] == current_path
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-5 w-5"),
        rx.el.span(item["name"]),
        href=item["href"],
        class_name=rx.cond(
            is_active,
            "flex items-center gap-3 rounded-lg bg-gray-100 px-3 py-2 text-gray-900 transition-all hover:text-gray-900",
            "flex items-center gap-3 rounded-lg px-3 py-2 text-gray-500 transition-all hover:text-gray-900",
        ),
    )


def sidebar() -> rx.Component:
    nav_items = rx.cond(AuthState.is_student, STUDENT_NAV, TEACHER_NAV)
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.icon("school", class_name="h-8 w-8 text-blue-600"),
                rx.el.span("Student Mgmt", class_name="text-lg font-bold"),
                class_name="flex items-center gap-2 p-4 border-b h-16",
            ),
            rx.el.nav(
                rx.foreach(
                    nav_items, lambda item: nav_item(item, AuthState.router.page.path)
                ),
                class_name="flex-1 flex flex-col items-start p-4 gap-2 text-sm font-medium",
            ),
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    rx.cond(
                        AuthState.current_user != None,
                        AuthState.current_user["email"],
                        "",
                    ),
                    class_name="text-sm font-semibold",
                ),
                rx.el.p(
                    rx.cond(
                        AuthState.current_user != None,
                        AuthState.current_user["role"].to_string().capitalize(),
                        "",
                    ),
                    class_name="text-xs text-gray-500",
                ),
                class_name="flex-1",
            ),
            rx.el.button(
                rx.icon("log-out", class_name="h-5 w-5"),
                on_click=AuthState.logout,
                class_name="p-2 rounded-md hover:bg-gray-100",
            ),
            class_name="mt-auto p-4 border-t flex items-center",
        ),
        class_name="hidden md:flex flex-col h-screen w-64 border-r bg-gray-50/40 fixed",
    )


def page_with_sidebar(content: rx.Component) -> rx.Component:
    return rx.el.div(
        sidebar(),
        rx.el.main(
            content, class_name="flex-1 md:ml-64 p-4 md:p-8 font-['Inter'] bg-white"
        ),
        class_name="min-h-screen w-full bg-gray-50",
    )