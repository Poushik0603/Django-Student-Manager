import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.student_state import StudentState


def fee_card(title: str, value: rx.Var, icon: str, color_class: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(rx.icon(icon, class_name=f"h-8 w-8 {color_class}")),
        rx.el.div(
            rx.el.p(title, class_name="text-md font-medium text-gray-500"),
            rx.el.p(
                f"${value.to(int).to_string()}",
                class_name="text-3xl font-bold text-gray-800",
            ),
        ),
        class_name="flex items-center gap-6 p-6 bg-white border border-gray-200 rounded-xl shadow-sm",
    )


def student_fees_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Fee Management", class_name="text-3xl font-bold text-gray-800 mb-6"
            ),
            rx.el.div(
                fee_card(
                    "Total Fees",
                    StudentState.student_details["total_fees"],
                    "file-text",
                    "text-blue-500",
                ),
                fee_card(
                    "Fees Paid",
                    StudentState.student_details["fees_paid"],
                    "check_check",
                    "text-green-500",
                ),
                fee_card(
                    "Remaining Balance",
                    StudentState.fee_balance,
                    "flag_triangle_right",
                    "text-red-500",
                ),
                class_name="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Payment Status",
                        class_name="text-xl font-semibold text-gray-700",
                    ),
                    rx.el.div(
                        StudentState.payment_status,
                        class_name=rx.cond(
                            StudentState.payment_status == "Paid in Full",
                            "px-4 py-2 rounded-full text-sm font-semibold bg-green-100 text-green-800 w-fit",
                            rx.cond(
                                StudentState.payment_status == "Partially Paid",
                                "px-4 py-2 rounded-full text-sm font-semibold bg-yellow-100 text-yellow-800 w-fit",
                                "px-4 py-2 rounded-full text-sm font-semibold bg-red-100 text-red-800 w-fit",
                            ),
                        ),
                    ),
                    class_name="flex items-center gap-4",
                ),
                rx.el.button(
                    rx.icon("dollar-sign", class_name="mr-2 h-4 w-4"),
                    "Pay Remaining Balance",
                    on_click=StudentState.handle_pay_fees,
                    is_disabled=StudentState.fee_balance <= 0,
                    class_name="flex items-center px-6 py-3 font-semibold text-white bg-blue-600 rounded-lg shadow-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 disabled:bg-gray-400 disabled:cursor-not-allowed transition-colors",
                ),
                class_name="flex justify-between items-center p-6 bg-white border border-gray-200 rounded-xl shadow-sm",
            ),
            class_name="max-w-5xl mx-auto",
        )
    )