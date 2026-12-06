
"""
EduManage AI - Helper Functions

Contains reusable utility functions for the project.
"""

import re
import uuid
from datetime import date, datetime

import pandas as pd


def format_currency(amount):
    """Format amount in Indian Rupees."""

    try:
        amount = float(amount)
        return f"₹{amount:,.2f}"

    except (ValueError, TypeError):
        return "₹0.00"


def format_date(value, output_format="%d-%m-%Y"):
    """Format date into a readable string."""

    if value is None or pd.isna(value):
        return "N/A"

    try:
        if isinstance(value, str):
            value = pd.to_datetime(value).date()

        elif isinstance(value, datetime):
            value = value.date()

        if isinstance(value, date):
            return value.strftime(output_format)

        return "N/A"

    except (ValueError, TypeError):
        return "N/A"


def calculate_percentage(obtained, total):
    """Calculate percentage safely."""

    try:
        obtained = float(obtained)
        total = float(total)

        if total <= 0:
            return 0.0

        return round((obtained / total) * 100, 2)

    except (ValueError, TypeError):
        return 0.0


def calculate_grade(marks, total_marks=100):
    """Calculate academic grade based on percentage."""

    percentage = calculate_percentage(marks, total_marks)

    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"

    return "F"


def get_result_status(marks, total_marks=100):
    """Return Pass or Fail status."""

    percentage = calculate_percentage(marks, total_marks)

    return "Pass" if percentage >= 40 else "Fail"


def format_student_name(name):
    """Clean and format a student's name."""

    if not isinstance(name, str):
        return ""

    return " ".join(name.strip().split()).title()


def validate_email(email):
    """Check whether an email address is valid."""

    if not isinstance(email, str):
        return False

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    return bool(re.fullmatch(pattern, email.strip()))


def clean_phone_number(phone):
    """Remove spaces and special characters from phone number."""

    if phone is None:
        return ""

    return re.sub(r"\D", "", str(phone))


def safe_int(value, default=0):
    """Convert a value into integer safely."""

    try:
        return int(float(value))

    except (ValueError, TypeError, OverflowError):
        return default


def safe_float(value, default=0.0):
    """Convert a value into float safely."""

    try:
        return float(value)

    except (ValueError, TypeError, OverflowError):
        return default


def clean_dataframe(data):
    """Clean a Pandas DataFrame."""

    if data is None:
        return pd.DataFrame()

    if not isinstance(data, pd.DataFrame):
        return pd.DataFrame(data)

    df = data.copy()

    # Remove duplicate records
    df = df.drop_duplicates()

    # Clean column names
    df.columns = [
        str(column).strip().lower().replace(" ", "_")
        for column in df.columns
    ]

    return df.reset_index(drop=True)


def get_attendance_percentage(present_days, total_days):
    """Calculate student attendance percentage."""

    return calculate_percentage(
        present_days,
        total_days
    )


def generate_unique_id():
    """Generate a unique identifier."""

    return str(uuid.uuid4())


def get_current_date():
    """Return today's date."""

    return date.today()


def get_current_datetime():
    """Return current date and time."""

    return datetime.now()


def truncate_text(text, max_length=50):
    """Shorten long text."""

    if not isinstance(text, str):
        return ""

    text = text.strip()

    if len(text) <= max_length:
        return text

    return text[:max_length - 3] + "..."


def get_performance_category(percentage):
    """Classify student performance."""

    percentage = safe_float(percentage)

    if percentage >= 90:
        return "Excellent"
    elif percentage >= 75:
        return "Very Good"
    elif percentage >= 60:
        return "Good"
    elif percentage >= 40:
        return "Average"

    return "Needs Improvement"


