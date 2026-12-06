
"""
EduManage AI
Smart Animated Student Management System
Main Application
"""

import streamlit as st
import pandas as pd
import numpy as np
import importlib
from datetime import datetime
from animations.styles import load_global_css

from config import (
    APP_NAME,
    APP_VERSION,
    PAGE_TITLE,
    PAGE_ICON,
    LAYOUT
)


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title=PAGE_TITLE,
    page_icon=PAGE_ICON,
    layout=LAYOUT,
    initial_sidebar_state="expanded"
)


# =====================================================
# GLOBAL CSS
# =====================================================

def load_app_css():

    st.markdown(
        """
        <style>

        @import url(
        'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap'
        );

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background:
                radial-gradient(
                    circle at 10% 0%,
                    #1b2b4b 0%,
                    #0b1220 45%,
                    #080d18 100%
                );
            color: #f8fafc;
        }

        .block-container {
            padding-top: 1.8rem;
            padding-bottom: 2rem;
        }

        [data-testid="stSidebar"] {
            background: linear-gradient(
                180deg,
                #111827,
                #172554
            );
            border-right: 1px solid #263650;
        }

        [data-testid="stMetric"] {
            background: rgba(30, 41, 59, 0.75);
            border: 1px solid rgba(96, 165, 250, 0.25);
            padding: 18px;
            border-radius: 15px;
            transition: 0.3s ease;
        }

        [data-testid="stMetric"]:hover {
            transform: translateY(-4px);
            border-color: #38bdf8;
            box-shadow: 0 8px 25px rgba(56, 189, 248, 0.15);
        }

        .stButton > button {
            border-radius: 10px;
            border: 1px solid #38bdf8;
            background: linear-gradient(
                90deg,
                #2563eb,
                #7c3aed
            );
            color: white;
            font-weight: 600;
            transition: 0.3s ease;
        }

        .stButton > button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 18px rgba(56, 189, 248, 0.25);
        }

        h1, h2, h3 {
            color: #e2e8f0;
            font-weight: 700;
        }

        [data-testid="stDataFrame"] {
            border: 1px solid #263650;
            border-radius: 12px;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# =====================================================
# SESSION INITIALIZATION
# =====================================================

def initialize_app():

    if "selected_page" not in st.session_state:
        st.session_state.selected_page = "Dashboard"

    if "welcome_shown" not in st.session_state:
        st.session_state.welcome_shown = False


# =====================================================
# DATABASE STATUS
# =====================================================

def get_database_status():

    try:
        from database.connection import get_connection

        connection = get_connection()

        if connection is None:
            return False

        connection.close()
        return True

    except Exception:
        return False


def show_database_status():

    connected = get_database_status()

    if connected:
        st.sidebar.success("Database Connected")
    else:
        st.sidebar.error("Database Disconnected")


# =====================================================
# SIDEBAR
# =====================================================

def show_sidebar():

    with st.sidebar:

        st.markdown(
            """
            # 🎓 EduManage AI
            **Smart Student Management**
            """
        )

        st.divider()

        pages = [
            "Dashboard",
            "Students",
            "Courses",
            "Attendance",
            "Fees",
            "Results",
            "Analytics",
            "About"
        ]

        selected = st.radio(
            "MAIN MENU",
            pages,
            index=pages.index(
                st.session_state.selected_page
            ) if st.session_state.selected_page in pages else 0
        )

        st.session_state.selected_page = selected

        st.divider()

        show_database_status()

        st.caption(
            f"Version {APP_VERSION}"
        )

        st.caption(
            "© EduManage AI"
        )

    return selected


# =====================================================
# NAVBAR
# =====================================================

def show_navbar():

    col1, col2 = st.columns([3, 1])

    with col1:
        st.title("🎓 EduManage AI")
        st.caption(
            "Smart Student Management Dashboard"
        )

    with col2:
        st.markdown(
            """
            <div style="
                text-align:right;
                padding-top:18px;
                color:#34d399;
                font-weight:600;
            ">
                ● System Active
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()


# =====================================================
# PAGE HEADING
# =====================================================

def show_section_heading(title, subtitle):

    st.title(title)
    st.caption(subtitle)


# =====================================================
# SAFE MODULE LOADER
# =====================================================

def load_page(module_name, function_name):

    try:

        module = importlib.import_module(module_name)

        page_function = getattr(
            module,
            function_name,
            None
        )

        if page_function is None:
            st.error(
                f"Function '{function_name}' not found "
                f"in {module_name}.py"
            )
            return

        page_function()

    except Exception as error:

        st.error(
            f"Unable to load {module_name}: {error}"
        )

        with st.expander("Technical Error Details"):
            st.exception(error)


# =====================================================
# DASHBOARD
# =====================================================

def show_dashboard():

    load_page(
        "modules.dashboard",
        "show_dashboard"
    )


# =====================================================
# STUDENTS
# =====================================================

def show_students():

    load_page(
        "modules.students",
        "show_students"
    )


# =====================================================
# COURSES
# =====================================================

def show_courses():

    load_page(
        "modules.courses",
        "show_courses"
    )


# =====================================================
# ATTENDANCE
# =====================================================

def show_attendance():

    load_page(
        "modules.attendance",
        "show_attendance"
    )


# =====================================================
# FEES
# =====================================================

def show_fees():

    load_page(
        "modules.fees",
        "show_fees"
    )


# =====================================================
# RESULTS
# =====================================================

def show_results():

    load_page(
        "modules.results",
        "show_results"
    )


# =====================================================
# ADVANCED ANALYTICS
# =====================================================

def show_analytics():

    show_section_heading(
        "Advanced Analytics",
        "Student performance and academic insights"
    )

    connection = None

    try:

        from database.connection import get_connection
        from analytics.analysis import analyze_student_performance

        connection = get_connection()

        if connection is None:
            st.error("Database connection failed.")
            return

        query = """
            SELECT
                s.name,
                r.marks,
                r.total_marks,
                c.course_name
            FROM results r
            JOIN students s
                ON r.student_id = s.student_id
            JOIN courses c
                ON r.course_id = c.course_id
        """

        data = pd.read_sql(
            query,
            connection
        )

        if data.empty:

            st.info(
                "No examination results available. "
                "Add results to view analytics."
            )

            return

        # Numeric conversion

        data["marks"] = pd.to_numeric(
            data["marks"],
            errors="coerce"
        )

        data["total_marks"] = pd.to_numeric(
            data["total_marks"],
            errors="coerce"
        )

        data = data.dropna(
            subset=["marks", "total_marks"]
        ).copy()

        data = data[
            data["total_marks"] > 0
        ].copy()

        if data.empty:
            st.warning("No valid marks found.")
            return

        # Calculate percentage

        data["percentage"] = (
            data["marks"] /
            data["total_marks"]
        ) * 100

        data["percentage"] = data[
            "percentage"
        ].round(2)

        # One-dimensional analysis DataFrame

        analysis_data = data[
            ["name", "percentage"]
        ].rename(
            columns={"percentage": "marks"}
        ).copy()

        result = analyze_student_performance(
            analysis_data
        )

        # =========================================
        # METRICS
        # =========================================

        st.subheader("Academic Overview")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric(
                "Total Records",
                len(data)
            )

        with col2:
            st.metric(
                "Average Marks",
                f"{data['percentage'].mean():.2f}%"
            )

        with col3:
            st.metric(
                "Highest Marks",
                f"{data['percentage'].max():.2f}%"
            )

        with col4:
            st.metric(
                "Pass Percentage",
                f"{result['pass_percentage']:.2f}%"
            )

        st.divider()

        # =========================================
        # PERFORMANCE CHART
        # =========================================

        st.subheader("Student Performance")

        performance_data = (
            analysis_data
            .groupby("name", as_index=False)["marks"]
            .mean()
            .sort_values("marks", ascending=False)
            .head(10)
        )

        st.bar_chart(
            performance_data.set_index("name")
        )

        # =========================================
        # GRADE DISTRIBUTION
        # =========================================

        st.subheader("Grade Distribution")

        grade_data = result.get(
            "grade_distribution",
            {}
        )

        if grade_data:

            grade_df = pd.DataFrame(
                list(grade_data.items()),
                columns=["Grade", "Students"]
            )

            st.bar_chart(
                grade_df.set_index("Grade")
            )

        # =========================================
        # PASS FAIL
        # =========================================

        st.subheader("Pass vs Fail Analysis")

        pass_col, fail_col = st.columns(2)

        with pass_col:
            st.metric(
                "Passed Students",
                result["passed_students"]
            )

        with fail_col:
            st.metric(
                "Failed Students",
                result["failed_students"]
            )

        # =========================================
        # TOP STUDENTS
        # =========================================

        st.subheader("🏆 Top 5 Students")

        top_students = result.get(
            "top_students",
            pd.DataFrame()
        )

        if not top_students.empty:

            st.dataframe(
                top_students[
                    ["name", "marks", "grade"]
                ],
                use_container_width=True,
                hide_index=True
            )

        # =========================================
        # COURSE PERFORMANCE
        # =========================================

        st.subheader("Course-wise Performance")

        course_summary = (
            data.groupby("course_name")
            .agg(
                average_marks=("percentage", "mean"),
                highest_marks=("percentage", "max"),
                lowest_marks=("percentage", "min"),
                total_records=("percentage", "count")
            )
            .round(2)
            .reset_index()
        )

        st.dataframe(
            course_summary,
            use_container_width=True,
            hide_index=True
        )

        # =========================================
        # COMPLETE RECORDS
        # =========================================

        st.subheader("Complete Academic Records")

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )

    except Exception as error:

        st.error(
            f"Analytics could not be loaded: {error}"
        )

        with st.expander("Technical Error Details"):
            st.exception(error)

    finally:

        if connection is not None:

            try:
                connection.close()
            except Exception:
                pass


# =====================================================
# ABOUT
# =====================================================

def show_about():

    show_section_heading(
        "About EduManage AI",
        "An intelligent student management platform"
    )

    st.markdown(
        """
        ### 🎓 EduManage AI

        EduManage AI is a Student Management System
        built using Python, MySQL and Data Analytics.

        **Technology Stack**

        - Python
        - MySQL
        - Pandas
        - NumPy
        - Matplotlib
        - Streamlit
        - Plotly

        **Main Features**

        - Student Management
        - Course Management
        - Attendance Tracking
        - Fee Management
        - Examination Results
        - Academic Analytics
        - CSV, Excel and PDF Reports
        """
    )

    st.info(
        f"Application Version: {APP_VERSION}"
    )


# =====================================================
# PAGE ROUTER
# =====================================================

def route_page(page):

    page_functions = {
        "Dashboard": show_dashboard,
        "Students": show_students,
        "Courses": show_courses,
        "Attendance": show_attendance,
        "Fees": show_fees,
        "Results": show_results,
        "Analytics": show_analytics,
        "About": show_about
    }

    selected_function = page_functions.get(
        page,
        show_dashboard
    )

    selected_function()


# =====================================================
# MAIN APPLICATION
# =====================================================

def main():

    initialize_app()

    load_app_css()

    selected_page = show_sidebar()

    show_navbar()

    if not st.session_state.welcome_shown:

        st.toast(
            "Welcome to EduManage AI!",
            icon="🎓"
        )

        st.session_state.welcome_shown = True

    route_page(selected_page)

    st.divider()

    st.caption(
        f"🎓 {APP_NAME} | Version {APP_VERSION} | "
        "Built with Python and Streamlit"
    )


# =====================================================
# APPLICATION ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:
        main()

    except Exception as error:

        st.error(
            "Something went wrong while starting EduManage AI."
        )

        st.exception(error)


