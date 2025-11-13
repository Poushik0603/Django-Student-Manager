import reflex as rx
from app.states.auth_state import AuthState


def signup_page() -> rx.Component:
    return rx.el.main(
        rx.el.div(
            rx.el.div(
                rx.icon("school", class_name="h-8 w-8 text-blue-600"),
                rx.el.h1("Create an Account", class_name="text-2xl font-bold"),
                class_name="flex items-center gap-2 mb-8",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.div(
                        rx.el.label(
                            "Email", class_name="text-sm font-medium text-gray-700"
                        ),
                        rx.el.input(
                            type="email",
                            name="email",
                            placeholder="m@example.com",
                            required=True,
                            class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Password", class_name="text-sm font-medium text-gray-700"
                        ),
                        rx.el.input(
                            type="password",
                            name="password",
                            required=True,
                            class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Confirm Password",
                            class_name="text-sm font-medium text-gray-700",
                        ),
                        rx.el.input(
                            type="password",
                            name="confirm_password",
                            required=True,
                            class_name="mt-1 block w-full px-3 py-2 bg-white border border-gray-300 rounded-md shadow-sm focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.label(
                            "Role", class_name="text-sm font-medium text-gray-700"
                        ),
                        rx.el.select(
                            rx.el.option("Student", value="student"),
                            rx.el.option("Teacher", value="teacher"),
                            name="role",
                            default_value="student",
                            class_name="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-blue-500 focus:border-blue-500 sm:text-sm rounded-md",
                        ),
                        class_name="mb-6",
                    ),
                    rx.el.button(
                        "Sign Up",
                        type="submit",
                        class_name="w-full flex justify-center py-2 px-4 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-blue-600 hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-blue-500",
                    ),
                ),
                on_submit=AuthState.handle_signup,
                width="100%",
            ),
            rx.el.div(
                "Already have an account? ",
                rx.el.a(
                    "Log in",
                    href="/",
                    class_name="font-medium text-blue-600 hover:text-blue-500",
                ),
                class_name="mt-4 text-center text-sm text-gray-600",
            ),
            class_name="w-full max-w-md p-8 space-y-8 bg-white rounded-xl shadow-lg border border-gray-200",
        ),
        class_name="flex items-center justify-center min-h-screen bg-gray-50 font-['Inter']",
    )