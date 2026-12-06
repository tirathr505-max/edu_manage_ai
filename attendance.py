
"""
EduManage AI - Attendance Management Module

Features:
- Mark student attendance
- Present / Absent status
- View attendance records
- Search attendance
- Student-wise attendance percentage
- Export attendance CSV
"""

import streamlit as st
import pandas as pd

from database.connection import get_connection, close_connection
from components.ui import (
    show_section_heading,
    show_success_message,
    show_error_message,
    show_info_card
)


def get_students():
    """Fetch student list for attendance."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT student_id, name
            FROM students
            ORDER BY name
        """)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Unable to load students: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def mark_attendance(student_id, attendance_date, status):
    """Insert a student's attendance record."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO attendance
            (student_id, attendance_date, status)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (student_id, attendance_date, status)
        )

        connection.commit()

        return True, "Attendance marked successfully!"

    except Exception as error:
        connection.rollback()

        if "Duplicate entry" in str(error):
            return False, (
                "Attendance for this student and date "
                "has already been marked."
            )

        return False, f"Attendance error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def update_attendance(attendance_id, status):
    """Update an existing attendance record."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute("""
            UPDATE attendance
            SET status = %s
            WHERE attendance_id = %s
        """, (status, attendance_id))

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Attendance record not found or unchanged."

        return True, "Attendance updated successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Update error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_all_attendance():
    """Fetch all attendance records."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                a.attendance_id,
                a.student_id,
                s.name,
                a.attendance_date,
                a.status
            FROM attendance a
            INNER JOIN students s
                ON a.student_id = s.student_id
            ORDER BY a.attendance_date DESC,
                     a.attendance_id DESC
        """

        cursor.execute(query)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Attendance loading error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_attendance_summary():
    """Calculate overall attendance statistics."""

    connection = get_connection()

    if connection is None:
        return {
            "total": 0,
            "present": 0,
            "absent": 0,
            "percentage": 0
        }

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COUNT(*) AS total,
                SUM(status = 'Present') AS present,
                SUM(status = 'Absent') AS absent,
                ROUND(
                    SUM(status = 'Present') /
                    NULLIF(COUNT(*), 0) * 100,
                    2
                ) AS percentage
            FROM attendance
        """

        cursor.execute(query)
        result = cursor.fetchone()

        return {
            "total": result["total"] or 0,
            "present": result["present"] or 0,
            "absent": result["absent"] or 0,
            "percentage": float(result["percentage"] or 0)
        }

    except Exception as error:
        st.error(f"Summary error: {error}")
        return {
            "total": 0,
            "present": 0,
            "absent": 0,
            "percentage": 0
        }

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_student_attendance_summary():
    """Calculate attendance percentage for each student."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                s.student_id,
                s.name,
                COUNT(a.attendance_id) AS total_days,
                SUM(a.status = 'Present') AS present_days,
                SUM(a.status = 'Absent') AS absent_days,
                ROUND(
                    SUM(a.status = 'Present') /
                    NULLIF(COUNT(a.attendance_id), 0) * 100,
                    2
                ) AS attendance_percentage
            FROM students s
            LEFT JOIN attendance a
                ON s.student_id = a.student_id
            GROUP BY s.student_id, s.name
            ORDER BY attendance_percentage DESC
        """

        cursor.execute(query)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Student summary error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def show_mark_attendance():

    st.markdown("### Mark Student Attendance")

    students = get_students()

    if students.empty:
        show_info_card(
            "No Students Found",
            "Please add students before marking attendance."
        )
        return

    with st.form("attendance_form"):

        student_options = {
            f"{row['name']} (ID: {row['student_id']})":
            int(row["student_id"])
            for _, row in students.iterrows()
        }

        selected_student = st.selectbox(
            "Select Student",
            list(student_options.keys())
        )

        attendance_date = st.date_input(
            "Attendance Date"
        )

        status = st.radio(
            "Attendance Status",
            ["Present", "Absent"],
            horizontal=True
        )

        submitted = st.form_submit_button(
            "Save Attendance",
            use_container_width=True
        )

        if submitted:

            student_id = student_options[selected_student]

            success, message = mark_attendance(
                student_id,
                attendance_date,
                status
            )

            if success:
                show_success_message(message)
            else:
                show_error_message(message)


def show_view_attendance():

    st.markdown("### Attendance Records")

    attendance = get_all_attendance()

    if attendance.empty:
        show_info_card(
            "No Attendance Records",
            "Mark attendance to see records here."
        )
        return

    search = st.text_input(
        "Search Student",
        placeholder="Enter student name",
        key="attendance_search"
    )

    if search:
        attendance = attendance[
            attendance["name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.metric(
        "Attendance Records Found",
        len(attendance)
    )

    st.dataframe(
        attendance,
        use_container_width=True,
        hide_index=True
    )

    csv_data = attendance.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Attendance CSV",
        data=csv_data,
        file_name="attendance_records.csv",
        mime="text/csv"
    )


def show_update_attendance():

    st.markdown("### Update Attendance")

    attendance = get_all_attendance()

    if attendance.empty:
        show_info_card(
            "No Records Found",
            "There are no attendance records to update."
        )
        return

    record_options = {
        (
            f"ID: {row['attendance_id']} | "
            f"{row['name']} | "
            f"{row['attendance_date']} | "
            f"{row['status']}"
        ): int(row["attendance_id"])
        for _, row in attendance.iterrows()
    }

    selected_record = st.selectbox(
        "Select Attendance Record",
        list(record_options.keys())
    )

    attendance_id = record_options[selected_record]

    current_status = attendance.loc[
        attendance["attendance_id"] == attendance_id,
        "status"
    ].iloc[0]

    status_options = ["Present", "Absent"]

    new_status = st.selectbox(
        "New Attendance Status",
        status_options,
        index=status_options.index(current_status)
    )

    if st.button("Update Attendance", use_container_width=True):

        success, message = update_attendance(
            attendance_id,
            new_status
        )

        if success:
            show_success_message(message)
        else:
            show_error_message(message)


def show_attendance_summary():

    st.markdown("### Overall Attendance Summary")

    summary = get_attendance_summary()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Records", summary["total"])
    col2.metric("Present", summary["present"])
    col3.metric("Absent", summary["absent"])
    col4.metric("Attendance", f"{summary['percentage']}%")

    st.markdown("### Student-wise Attendance")

    student_summary = get_student_attendance_summary()

    if student_summary.empty:
        show_info_card(
            "No Summary Available",
            "Attendance statistics will appear here."
        )
        return

    st.dataframe(
        student_summary,
        use_container_width=True,
        hide_index=True
    )

    csv_data = student_summary.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Attendance Summary",
        data=csv_data,
        file_name="student_attendance_summary.csv",
        mime="text/csv"
    )


def show_attendance():

    show_section_heading(
        "Attendance Management",
        "Track, update and analyze student attendance"
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Mark Attendance",
        "View Records",
        "Update Attendance",
        "Analytics"
    ])

    with tab1:
        show_mark_attendance()

    with tab2:
        show_view_attendance()

    with tab3:
        show_update_attendance()

    with tab4:
        show_attendance_summary()



