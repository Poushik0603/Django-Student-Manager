import reflex as rx
from app.components.sidebar import page_with_sidebar
from app.states.student_state import StudentState


def notification_item(notification: rx.Var) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "mail",
                class_name=rx.cond(
                    notification["is_read"],
                    "h-6 w-6 text-gray-400",
                    "h-6 w-6 text-blue-500",
                ),
            ),
            rx.el.p(
                notification["message"],
                class_name=rx.cond(
                    notification["is_read"],
                    "text-gray-600",
                    "font-semibold text-gray-800",
                ),
            ),
            class_name="flex items-center gap-4 flex-1",
        ),
        rx.cond(
            ~notification["is_read"],
            rx.el.button(
                "Mark as Read",
                on_click=lambda: StudentState.mark_notification_as_read(
                    notification["id"]
                ),
                class_name="px-3 py-1 text-xs font-medium text-blue-600 bg-blue-100 rounded-full hover:bg-blue-200",
            ),
            rx.el.span("Read", class_name="text-xs text-gray-500 font-medium"),
        ),
        class_name="flex items-center justify-between p-4 bg-white border-b border-gray-200",
    )


def student_notifications_page() -> rx.Component:
    return page_with_sidebar(
        rx.el.div(
            rx.el.h1(
                "Notifications", class_name="text-3xl font-bold text-gray-800 mb-6"
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        "All",
                        on_click=lambda: StudentState.set_notification_filter("all"),
                        class_name=rx.cond(
                            StudentState.notification_filter == "all",
                            "px-4 py-2 text-sm font-semibold text-white bg-blue-600 rounded-md",
                            "px-4 py-2 text-sm font-medium text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300",
                        ),
                    ),
                    rx.el.button(
                        "Unread",
                        on_click=lambda: StudentState.set_notification_filter("unread"),
                        class_name=rx.cond(
                            StudentState.notification_filter == "unread",
                            "px-4 py-2 text-sm font-semibold text-white bg-blue-600 rounded-md",
                            "px-4 py-2 text-sm font-medium text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300",
                        ),
                    ),
                    rx.el.button(
                        "Read",
                        on_click=lambda: StudentState.set_notification_filter("read"),
                        class_name=rx.cond(
                            StudentState.notification_filter == "read",
                            "px-4 py-2 text-sm font-semibold text-white bg-blue-600 rounded-md",
                            "px-4 py-2 text-sm font-medium text-gray-700 bg-gray-200 rounded-md hover:bg-gray-300",
                        ),
                    ),
                    class_name="flex items-center gap-2 mb-4",
                ),
                rx.el.div(
                    rx.cond(
                        StudentState.filtered_notifications.length() > 0,
                        rx.foreach(
                            StudentState.filtered_notifications, notification_item
                        ),
                        rx.el.div(
                            rx.el.p(
                                "No notifications found.", class_name="text-gray-500"
                            ),
                            class_name="p-6 text-center bg-gray-50 border-2 border-dashed border-gray-300 rounded-lg",
                        ),
                    ),
                    class_name="bg-white border border-gray-200 rounded-lg shadow-sm overflow-hidden",
                ),
                class_name="max-w-4xl mx-auto",
            ),
        )
    )