
"""
EduManage AI - Dashboard Module

Main dashboard for Student Management System.
Displays student statistics, attendance, fees,
academic performance and recent student records.
"""

import streamlit as st
import pandas as pd

from database.connection import get_connection, close_connection
from components.cards import show_dashboard_cards
from components.ui import (
    show_section_heading,
    show_info_card
)
from analytics.charts import create_performance_chart


def get_dashboard_data():
    """Fetch dashboard statistics from MySQL."""

    connection = get_connection()

    if connection is None:
        return None

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        queries = {
            "total_students": "SELECT COUNT(*) AS total FROM students",
            "total_courses": "SELECT COUNT(*) AS total FROM courses",
            "attendance": """
                SELECT
                    ROUND(
                        SUM(CASE WHEN status = 'Present' THEN 1 ELSE 0 END)
                        / NULLIF(COUNT(*), 0) * 100, 2
                    ) AS percentage
                FROM attendance
            """,
            "fees": """
                SELECT
                    COALESCE(SUM(amount), 0) AS total
                FROM fees
                WHERE payment_status = 'Paid'
            """,
            "average_marks": """
                SELECT ROUND(AVG(marks), 2) AS average
                FROM results
            """
        }

        data = {}

        for key, query in queries.items():
            cursor.execute(query)
            result = cursor.fetchone()

            if key == "total_students" or key == "total_courses":
                data[key] = result["total"] or 0
            elif key == "attendance":
                data[key] = result["percentage"] or 0
            elif key == "fees":
                data[key] = float(result["total"] or 0)
            else:
                data[key] = float(result["average"] or 0)

        return data

    except Exception as error:
        st.error(f"Dashboard data error: {error}")
        return None

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_recent_students(limit=5):
    """Fetch recently admitted students."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                student_id,
                name,
                email,
                city,
                admission_date
            FROM students
            ORDER BY student_id DESC
            LIMIT %s
        """

        cursor.execute(query, (limit,))
        records = cursor.fetchall()

        return pd.DataFrame(records)

    except Exception as error:
        st.error(f"Recent students error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_top_students(limit=5):
    """Fetch top performing students."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                s.name,
                ROUND(AVG(r.marks), 2) AS marks
            FROM results r
            INNER JOIN students s
                ON r.student_id = s.student_id
            GROUP BY s.student_id, s.name
            ORDER BY marks DESC
            LIMIT %s
        """

        cursor.execute(query, (limit,))
        records = cursor.fetchall()

        return pd.DataFrame(records)

    except Exception as error:
        st.error(f"Top students error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()


def show_dashboard():

    # Dashboard heading
    show_section_heading(
        "Dashboard Overview",
        "Welcome to EduManage AI - Student Management System"
    )

    # Database connection status
    dashboard_data = get_dashboard_data()

    if dashboard_data is None:
        st.error(
            "MySQL database is not connected. "
            "Please check config.py and your MySQL server."
        )
        return

    st.success("Database connected successfully!")

    # Animated dashboard metric cards
    show_dashboard_cards(
        total_students=dashboard_data["total_students"],
        total_courses=dashboard_data["total_courses"],
        attendance=dashboard_data["attendance"],
        fees_collection=dashboard_data["fees"],
        average_marks=dashboard_data["average_marks"]
    )

    st.markdown("---")

    # Recent students
    show_section_heading(
        "Recent Students",
        "Latest students added to the system"
    )

    recent_students = get_recent_students()

    if not recent_students.empty:
        st.dataframe(
            recent_students,
            use_container_width=True,
            hide_index=True
        )
    else:
        show_info_card(
            "No Students Found",
            "Add students to see their records here."
        )

    st.markdown("---")

    # Top performers
    show_section_heading(
        "Top Performing Students",
        "Students ranked by average marks"
    )

    top_students = get_top_students()

    if not top_students.empty:
        st.dataframe(
            top_students,
            use_container_width=True,
            hide_index=True
        )

        # Performance chart
        st.markdown("### Performance Chart")

        chart = create_performance_chart(top_students)

        if chart is not None:
            st.pyplot(chart, use_container_width=True)

    else:
        show_info_card(
            "No Results Available",
            "Student performance will appear after results are added."
        )

    st.markdown("---")

    # Footer
    st.caption(
        "EduManage AI | Student Management System | Version 1.0.0"
    )


