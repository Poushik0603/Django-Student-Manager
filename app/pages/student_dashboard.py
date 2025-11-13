import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.auth_state import AuthState
from app.states.student_state import StudentState


def stat_card(title: str, value: rx.Var, icon: str, color: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name=f"h-6 w-6 {color}"),
            class_name="p-3 rounded-lg bg-gray-100",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-2xl font-semibold text-gray-800"),
        ),
        class_name="flex items-center gap-4 p-4 bg-white border border-gray-200 rounded-lg shadow-sm",
    )


def student_dashboard_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Student Dashboard", class_name="text-3xl font-bold text-gray-800"
                ),
                rx.el.p(
                    "Welcome, ",
                    rx.cond(
                        AuthState.current_user != None,
                        AuthState.current_user["email"],
                        "Student",
                    ),
                    class_name="text-gray-600 mt-1",
                ),
                class_name="mb-6",
            ),
            rx.el.div(
                stat_card(
                    "Total Fees",
                    f"${StudentState.student_details['total_fees'].to(int).to_string()}",
                    "dollar-sign",
                    "text-green-600",
                ),
                stat_card(
                    "Fees Paid",
                    f"${StudentState.student_details['fees_paid'].to(int).to_string()}",
                    "check_check",
                    "text-blue-600",
                ),
                stat_card(
                    "Remaining Balance",
                    f"${StudentState.fee_balance.to(int).to_string()}",
                    "badge_alert",
                    "text-red-600",
                ),
                stat_card(
                    "Courses Enrolled",
                    StudentState.registered_courses.length().to_string(),
                    "book-open",
                    "text-purple-600",
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6",
            ),
        )
    )