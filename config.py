
"""
EduManage AI - Application Configuration

Central configuration for:
- Application settings
- MySQL database
- UI colors
- Dashboard settings
- File paths
"""

import os


# ==========================================
# APPLICATION SETTINGS
# ==========================================

APP_NAME = "EduManage AI"

APP_VERSION = "1.0.0"

APP_DESCRIPTION = (
    "Smart Animated Student Management System"
)

PAGE_TITLE = "EduManage AI - Student Management"

PAGE_ICON = "🎓"

LAYOUT = "wide"


# ==========================================
# DATABASE CONFIGURATION
# ==========================================

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),

    "user": os.getenv("DB_USER", "root"),

    # Replace YOUR_MYSQL_PASSWORD with your actual password
    "password": os.getenv(
        "DB_PASSWORD",
        "yadav"
    ),

    "database": os.getenv(
        "DB_NAME",
        "student_management"
    ),

    "port": int(os.getenv("DB_PORT", "3306")),

    "autocommit": False,

    "connection_timeout": 10
}


# ==========================================
# UI COLOR CONFIGURATION
# ==========================================

COLORS = {

    "background": "#080D18",

    "sidebar": "#111827",

    "card": "#172033",

    "primary": "#8B5CF6",

    "secondary": "#06B6D4",

    "success": "#10B981",

    "warning": "#F59E0B",

    "danger": "#EF4444",

    "text": "#F8FAFC",

    "muted": "#94A3B8",

    "border": "#263449",

    "gradient_start": "#8B5CF6",

    "gradient_end": "#06B6D4"
}


# ==========================================
# DASHBOARD SETTINGS
# ==========================================

DASHBOARD_SETTINGS = {

    "recent_students_limit": 5,

    "top_students_limit": 5,

    "chart_height": 400,

    "show_animations": True,

    "show_database_status": True
}


# ==========================================
# STUDENT SETTINGS
# ==========================================

STUDENT_SETTINGS = {

    "minimum_age": 3,

    "maximum_age": 100,

    "maximum_name_length": 100,

    "default_gender": "Other"
}


# ==========================================
# RESULT SETTINGS
# ==========================================

RESULT_SETTINGS = {

    "passing_percentage": 40,

    "grades": {
        "A+": 90,
        "A": 80,
        "B": 70,
        "C": 60,
        "D": 40,
        "F": 0
    }
}


# ==========================================
# ATTENDANCE SETTINGS
# ==========================================

ATTENDANCE_SETTINGS = {

    "present_status": "Present",

    "absent_status": "Absent",

    "minimum_attendance_percentage": 75
}


# ==========================================
# FILE PATHS
# ==========================================

BASE_DIR = os.path.dirname(
    os.path.abspath(__file__)
)

ASSETS_DIR = os.path.join(BASE_DIR, "assets")

DATA_DIR = os.path.join(BASE_DIR, "data")

EXPORT_DIR = os.path.join(BASE_DIR, "exports")

REPORTS_DIR = os.path.join(BASE_DIR, "generated_reports")


# Create required directories automatically
os.makedirs(ASSETS_DIR, exist_ok=True)

os.makedirs(DATA_DIR, exist_ok=True)

os.makedirs(EXPORT_DIR, exist_ok=True)

os.makedirs(REPORTS_DIR, exist_ok=True)


# ==========================================
# EXPORT SETTINGS
# ==========================================

EXPORT_SETTINGS = {

    "csv_encoding": "utf-8-sig",

    "excel_engine": "openpyxl",

    "default_format": "csv"
}


# ==========================================
# APPLICATION INFORMATION
# ==========================================

APP_INFO = {

    "name": APP_NAME,

    "version": APP_VERSION,

    "description": APP_DESCRIPTION,

    "developer": "EduManage AI Team",

    "technology": [
        "Python",
        "MySQL",
        "Pandas",
        "NumPy",
        "Matplotlib",
        "Streamlit",
        "Plotly"
    ]
}


