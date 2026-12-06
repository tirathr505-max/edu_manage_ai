
"""
EduManage AI - Input Validation Module

Validates student, course, attendance, fees and result data.
"""

import re
from datetime import date


def validate_required(value, field_name="Field"):
    """Check whether a required field is empty."""

    if value is None or str(value).strip() == "":
        return False, f"{field_name} is required."

    return True, "Valid."


def validate_name(name):
    """Validate student or course name."""

    if not isinstance(name, str) or not name.strip():
        return False, "Name is required."

    name = name.strip()

    if len(name) < 2:
        return False, "Name must contain at least 2 characters."

    if len(name) > 100:
        return False, "Name cannot exceed 100 characters."

    if not re.fullmatch(r"[A-Za-z\s.'-]+", name):
        return False, "Name contains invalid characters."

    return True, "Valid name."


def validate_email(email):
    """Validate email address."""

    if not isinstance(email, str) or not email.strip():
        return False, "Email is required."

    email = email.strip()

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.fullmatch(pattern, email):
        return False, "Please enter a valid email address."

    return True, "Valid email."


def validate_phone(phone):
    """Validate Indian mobile number."""

    if phone is None:
        return False, "Phone number is required."

    phone = re.sub(r"[\s-]", "", str(phone).strip())

    if phone.startswith("+91"):
        phone = phone[3:]

    if not re.fullmatch(r"[6-9]\d{9}", phone):
        return False, "Enter a valid 10-digit Indian mobile number."

    return True, "Valid phone number."


def validate_age(age):
    """Validate student age."""

    try:
        age = int(age)
    except (ValueError, TypeError):
        return False, "Age must be a valid number."

    if age < 3 or age > 100:
        return False, "Age must be between 3 and 100."

    return True, "Valid age."


def validate_gender(gender):
    """Validate gender selection."""

    allowed = ["Male", "Female", "Other"]

    if gender not in allowed:
        return False, "Please select a valid gender."

    return True, "Valid gender."


def validate_city(city):
    """Validate city name."""

    if not isinstance(city, str) or not city.strip():
        return False, "City is required."

    if len(city.strip()) > 100:
        return False, "City name is too long."

    return True, "Valid city."


def validate_course(course_name, duration, fees):
    """Validate course information."""

    valid, message = validate_name(course_name)

    if not valid:
        return False, message

    if not isinstance(duration, str) or not duration.strip():
        return False, "Course duration is required."

    if len(duration.strip()) > 50:
        return False, "Course duration is too long."

    try:
        fees = float(fees)
    except (ValueError, TypeError):
        return False, "Course fees must be numeric."

    if fees <= 0:
        return False, "Course fees must be greater than zero."

    return True, "Course details are valid."


def validate_fees(amount):
    """Validate fee amount."""

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        return False, "Fee amount must be numeric."

    if amount <= 0:
        return False, "Fee amount must be greater than zero."

    if amount > 10000000:
        return False, "Fee amount is too large."

    return True, "Valid fee amount."


def validate_payment_status(status):
    """Validate payment status."""

    allowed = ["Paid", "Pending"]

    if status not in allowed:
        return False, "Payment status must be Paid or Pending."

    return True, "Valid payment status."


def validate_marks(marks, total_marks=100):
    """Validate examination marks."""

    try:
        marks = float(marks)
        total_marks = float(total_marks)
    except (ValueError, TypeError):
        return False, "Marks must be numeric."

    if total_marks <= 0:
        return False, "Total marks must be greater than zero."

    if marks < 0:
        return False, "Marks cannot be negative."

    if marks > total_marks:
        return False, "Marks cannot exceed total marks."

    return True, "Valid marks."


def validate_attendance_status(status):
    """Validate attendance status."""

    allowed = ["Present", "Absent"]

    if status not in allowed:
        return False, "Status must be Present or Absent."

    return True, "Valid attendance status."


def validate_date(input_date):
    """Validate date and prevent future dates."""

    if input_date is None:
        return False, "Date is required."

    if isinstance(input_date, str):
        try:
            input_date = date.fromisoformat(input_date)
        except ValueError:
            return False, "Enter date in YYYY-MM-DD format."

    if not isinstance(input_date, date):
        return False, "Invalid date."

    if input_date > date.today():
        return False, "Future dates are not allowed."

    return True, "Valid date."


def validate_student_data(name, email, phone, age, gender, city):
    """Validate all student fields together."""

    validations = [
        validate_name(name),
        validate_email(email),
        validate_phone(phone),
        validate_age(age),
        validate_gender(gender),
        validate_city(city)
    ]

    for valid, message in validations:
        if not valid:
            return False, message

    return True, "All student details are valid."


def validate_result_data(marks, total_marks, exam_date):
    """Validate complete examination result."""

    valid, message = validate_marks(marks, total_marks)

    if not valid:
        return False, message

    valid, message = validate_date(exam_date)

    if not valid:
        return False, message

    return True, "Result details are valid."


