
"""
EduManage AI - Courses Management Module

Features:
- Add courses
- View all courses
- Search courses
- Update course details
- Delete courses
- Export course records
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


def get_all_courses():
    """Fetch all courses from MySQL."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                course_id,
                course_name,
                duration,
                fees
            FROM courses
            ORDER BY course_id DESC
        """

        cursor.execute(query)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Unable to load courses: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def add_course(course_name, duration, fees):
    """Add a new course."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO courses
            (course_name, duration, fees)
            VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (course_name, duration, fees)
        )

        connection.commit()

        return True, "Course added successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Error adding course: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def update_course(course_id, course_name, duration, fees):
    """Update course details."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE courses
            SET
                course_name = %s,
                duration = %s,
                fees = %s
            WHERE course_id = %s
        """

        cursor.execute(
            query,
            (course_name, duration, fees, course_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Course not found or no changes made."

        return True, "Course updated successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Error updating course: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def delete_course(course_id):
    """Delete a course."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM courses WHERE course_id = %s",
            (course_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Course not found."

        return True, "Course deleted successfully!"

    except Exception as error:
        connection.rollback()
        return False, (
            "Course could not be deleted. "
            "It may be linked to existing student results. "
            f"Details: {error}"
        )

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def validate_course(course_name, duration, fees):
    """Validate course details."""

    if not course_name.strip():
        return "Course name is required."

    if not duration.strip():
        return "Course duration is required."

    if fees <= 0:
        return "Course fees must be greater than zero."

    return None


def show_add_course():

    st.markdown("### Add New Course")

    with st.form("add_course_form", clear_on_submit=True):

        course_name = st.text_input(
            "Course Name *",
            placeholder="Example: Python Programming"
        )

        duration = st.text_input(
            "Course Duration *",
            placeholder="Example: 6 Months"
        )

        fees = st.number_input(
            "Course Fees (₹) *",
            min_value=1.0,
            value=5000.0,
            step=500.0
        )

        submitted = st.form_submit_button(
            "Add Course",
            use_container_width=True
        )

        if submitted:

            error = validate_course(
                course_name,
                duration,
                fees
            )

            if error:
                show_error_message(error)

            else:
                success, message = add_course(
                    course_name.strip(),
                    duration.strip(),
                    fees
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_view_courses():

    st.markdown("### All Courses")

    courses = get_all_courses()

    if courses.empty:
        show_info_card(
            "No Courses Found",
            "Add a new course to see course records."
        )
        return

    search = st.text_input(
        "Search Course",
        placeholder="Enter course name or duration",
        key="course_search"
    )

    if search:
        mask = courses.astype(str).apply(
            lambda column: column.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        courses = courses[mask]

    st.metric("Total Courses Found", len(courses))

    st.dataframe(
        courses,
        use_container_width=True,
        hide_index=True
    )

    csv_data = courses.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Courses CSV",
        data=csv_data,
        file_name="course_records.csv",
        mime="text/csv"
    )


def show_update_course():

    st.markdown("### Update Course")

    courses = get_all_courses()

    if courses.empty:
        show_info_card(
            "No Courses Found",
            "Add a course before updating it."
        )
        return

    selected_id = st.selectbox(
        "Select Course ID",
        courses["course_id"].tolist(),
        key="update_course_id"
    )

    course = courses[
        courses["course_id"] == selected_id
    ].iloc[0]

    with st.form("update_course_form"):

        course_name = st.text_input(
            "Course Name",
            value=str(course["course_name"])
        )

        duration = st.text_input(
            "Duration",
            value=str(course["duration"] or "")
        )

        fees = st.number_input(
            "Course Fees (₹)",
            min_value=1.0,
            value=float(course["fees"]),
            step=500.0
        )

        submitted = st.form_submit_button(
            "Update Course",
            use_container_width=True
        )

        if submitted:

            error = validate_course(
                course_name,
                duration,
                fees
            )

            if error:
                show_error_message(error)

            else:
                success, message = update_course(
                    selected_id,
                    course_name.strip(),
                    duration.strip(),
                    fees
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_delete_course():

    st.markdown("### Delete Course")

    courses = get_all_courses()

    if courses.empty:
        show_info_card(
            "No Courses Found",
            "There are no courses to delete."
        )
        return

    selected_id = st.selectbox(
        "Select Course ID to Delete",
        courses["course_id"].tolist(),
        key="delete_course_id"
    )

    course = courses[
        courses["course_id"] == selected_id
    ].iloc[0]

    st.warning(
        f"You are about to delete: {course['course_name']}"
    )

    confirm = st.checkbox(
        "I confirm that I want to delete this course."
    )

    if st.button(
        "Delete Course",
        type="primary",
        disabled=not confirm
    ):

        success, message = delete_course(selected_id)

        if success:
            show_success_message(message)
            st.rerun()
        else:
            show_error_message(message)


def show_courses():

    show_section_heading(
        "Course Management",
        "Manage courses, durations and course fees"
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Add Course",
        "View Courses",
        "Update Course",
        "Delete Course"
    ])

    with tab1:
        show_add_course()

    with tab2:
        show_view_courses()

    with tab3:
        show_update_course()

    with tab4:
        show_delete_course()


