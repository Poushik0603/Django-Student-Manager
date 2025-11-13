import reflex as rx
import bcrypt
from typing import Literal, cast
from app.models import User, Student, Teacher

DUMMY_USERS: list[User] = [
    {
        "id": 1,
        "email": "teacher@example.com",
        "password": bcrypt.hashpw(b"teacher123", bcrypt.gensalt()).decode(),
        "role": "teacher",
    },
    {
        "id": 2,
        "email": "student@example.com",
        "password": bcrypt.hashpw(b"student123", bcrypt.gensalt()).decode(),
        "role": "student",
    },
]
DUMMY_STUDENTS: list[Student] = [
    {"user_id": 2, "total_fees": 5000.0, "fees_paid": 2500.0}
]
DUMMY_TEACHERS: list[Teacher] = [{"user_id": 1, "department": "Computer Science"}]


class AuthState(rx.State):
    is_logged_in: bool = False
    current_user: User | None = None
    error_message: str = ""
    role: Literal["student", "teacher"] = "student"

    @rx.var
    def get_current_user(self) -> User | None:
        return self.current_user

    def _get_user(self, email: str) -> User | None:
        return next((user for user in DUMMY_USERS if user["email"] == email), None)

    @rx.event
    def handle_login(self, form_data: dict) -> rx.event.EventSpec:
        email = form_data.get("email")
        password = form_data.get("password")
        if not email or not password:
            self.error_message = "Email and password are required."
            return rx.toast.error(self.error_message)
        user = self._get_user(email)
        if user and bcrypt.checkpw(password.encode(), user["password"].encode()):
            self.is_logged_in = True
            self.current_user = user
            self.error_message = ""
            if user["role"] == "student":
                return rx.redirect("/student/dashboard")
            else:
                return rx.redirect("/teacher/dashboard")
        self.error_message = "Invalid email or password."
        return rx.toast.error(self.error_message)

    @rx.event
    def handle_signup(self, form_data: dict) -> rx.event.EventSpec:
        email = form_data.get("email")
        password = form_data.get("password")
        confirm_password = form_data.get("confirm_password")
        role = form_data.get("role", "student")
        if not email or not password or (not confirm_password):
            self.error_message = "All fields are required."
            return rx.toast.error(self.error_message)
        if password != confirm_password:
            self.error_message = "Passwords do not match."
            return rx.toast.error(self.error_message)
        if self._get_user(email):
            self.error_message = "User with this email already exists."
            return rx.toast.error(self.error_message)
        new_user: User = {
            "id": len(DUMMY_USERS) + 1,
            "email": email,
            "password": bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode(),
            "role": cast(Literal["student", "teacher"], role),
        }
        DUMMY_USERS.append(new_user)
        if role == "student":
            new_student: Student = {
                "user_id": new_user["id"],
                "total_fees": 5000.0,
                "fees_paid": 0.0,
            }
            DUMMY_STUDENTS.append(new_student)
        else:
            new_teacher: Teacher = {
                "user_id": new_user["id"],
                "department": "Not Assigned",
            }
            DUMMY_TEACHERS.append(new_teacher)
        self.error_message = ""
        self.role = "student"
        yield rx.toast.success("Signup successful! Please log in.")
        return rx.redirect("/")

    @rx.event
    def logout(self) -> rx.event.EventSpec:
        self.is_logged_in = False
        self.current_user = None
        self.reset()
        return rx.redirect("/")

    @rx.var
    def is_student(self) -> bool:
        return self.current_user is not None and self.current_user["role"] == "student"

    @rx.var
    def is_teacher(self) -> bool:
        return self.current_user is not None and self.current_user["role"] == "teacher"

    @rx.var
    def teacher_email_map(self) -> dict[int, str]:
        return {
            user["id"]: user["email"]
            for user in DUMMY_USERS
            if user["role"] == "teacher"
        }

    @rx.event
    def check_login(self):
        route = self.router.page.path
        if not self.is_logged_in:
            if route not in ["/", "/signup"]:
                return rx.redirect("/")
        else:
            user_role = cast(User, self.current_user)["role"]
            if route == "/" or route == "/signup":
                if user_role == "student":
                    return rx.redirect("/student/dashboard")
                else:
                    return rx.redirect("/teacher/dashboard")
            if user_role == "student" and (not route.startswith("/student")):
                return rx.redirect("/student/dashboard")
            if user_role == "teacher" and (not route.startswith("/teacher")):
                return rx.redirect("/teacher/dashboard")