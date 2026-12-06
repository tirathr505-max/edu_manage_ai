
"""
EduManage AI - Results Management Module

Features:
- Add student exam results
- Automatic grade calculation
- Pass / Fail analysis
- View and search results
- Update and delete results
- Topper list
- Export results to CSV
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


PASSING_MARKS = 40


def calculate_grade(marks, total_marks=100):
    """Calculate grade using percentage."""

    percentage = (float(marks) / float(total_marks)) * 100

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


def get_students():
    """Fetch all students."""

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
        st.error(f"Student loading error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_courses():
    """Fetch all courses."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT course_id, course_name
            FROM courses
            ORDER BY course_name
        """)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Course loading error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def add_result(
    student_id,
    course_id,
    marks,
    total_marks,
    exam_date
):
    """Insert a new student result."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO results
            (student_id, course_id, marks, total_marks, exam_date)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (
                student_id,
                course_id,
                marks,
                total_marks,
                exam_date
            )
        )

        connection.commit()

        return True, "Student result added successfully!"

    except Exception as error:
        connection.rollback()

        if "Duplicate entry" in str(error):
            return False, (
                "A result for this student, course and exam date "
                "already exists."
            )

        return False, f"Result insertion error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_all_results():
    """Fetch all student results."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                r.result_id,
                r.student_id,
                s.name,
                r.course_id,
                c.course_name,
                r.marks,
                r.total_marks,
                r.exam_date
            FROM results r
            INNER JOIN students s
                ON r.student_id = s.student_id
            INNER JOIN courses c
                ON r.course_id = c.course_id
            ORDER BY r.exam_date DESC, r.result_id DESC
        """

        cursor.execute(query)

        results = pd.DataFrame(cursor.fetchall())

        if not results.empty:
            results["percentage"] = (
                results["marks"] /
                results["total_marks"]
            ) * 100

            results["grade"] = results.apply(
                lambda row: calculate_grade(
                    row["marks"],
                    row["total_marks"]
                ),
                axis=1
            )

            results["status"] = results["percentage"].apply(
                lambda value: (
                    "Pass" if value >= PASSING_MARKS else "Fail"
                )
            )

        return results

    except Exception as error:
        st.error(f"Result loading error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def update_result(
    result_id,
    marks,
    total_marks,
    exam_date
):
    """Update an existing result."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE results
            SET
                marks = %s,
                total_marks = %s,
                exam_date = %s
            WHERE result_id = %s
        """

        cursor.execute(
            query,
            (marks, total_marks, exam_date, result_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Result not found or no changes made."

        return True, "Result updated successfully!"

    except Exception as error:
        connection.rollback()

        if "Duplicate entry" in str(error):
            return False, "This exam date already has a result."

        return False, f"Result update error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def delete_result(result_id):
    """Delete a result record."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM results WHERE result_id = %s",
            (result_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Result not found."

        return True, "Result deleted successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Result deletion error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def validate_result(marks, total_marks):
    """Validate exam marks."""

    if total_marks <= 0:
        return "Total marks must be greater than zero."

    if marks < 0:
        return "Marks cannot be negative."

    if marks > total_marks:
        return "Obtained marks cannot exceed total marks."

    return None


def show_add_result():

    st.markdown("### Add Student Result")

    students = get_students()
    courses = get_courses()

    if students.empty:
        show_info_card(
            "No Students Found",
            "Please add students before adding results."
        )
        return

    if courses.empty:
        show_info_card(
            "No Courses Found",
            "Please add courses before adding results."
        )
        return

    student_options = {
        f"{row['name']} (ID: {row['student_id']})":
        int(row["student_id"])
        for _, row in students.iterrows()
    }

    course_options = {
        row["course_name"]: int(row["course_id"])
        for _, row in courses.iterrows()
    }

    with st.form("add_result_form"):

        col1, col2 = st.columns(2)

        with col1:
            selected_student = st.selectbox(
                "Select Student",
                list(student_options.keys())
            )

            selected_course = st.selectbox(
                "Select Course",
                list(course_options.keys())
            )

            exam_date = st.date_input("Exam Date")

        with col2:
            total_marks = st.number_input(
                "Total Marks",
                min_value=1.0,
                max_value=1000.0,
                value=100.0
            )

            marks = st.number_input(
                "Obtained Marks",
                min_value=0.0,
                max_value=float(total_marks),
                value=0.0
            )

        submitted = st.form_submit_button(
            "Save Result",
            use_container_width=True
        )

        if submitted:

            error = validate_result(marks, total_marks)

            if error:
                show_error_message(error)

            else:
                success, message = add_result(
                    student_options[selected_student],
                    course_options[selected_course],
                    marks,
                    total_marks,
                    exam_date
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_view_results():

    st.markdown("### All Student Results")

    results = get_all_results()

    if results.empty:
        show_info_card(
            "No Results Found",
            "Add exam results to see student performance."
        )
        return

    search = st.text_input(
        "Search Student or Course",
        key="result_search"
    )

    if search:
        mask = (
            results["name"].str.contains(
                search, case=False, na=False
            )
            |
            results["course_name"].str.contains(
                search, case=False, na=False
            )
        )

        results = results[mask]

    st.metric("Results Found", len(results))

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    csv_data = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Results CSV",
        data=csv_data,
        file_name="student_results.csv",
        mime="text/csv"
    )


def show_update_result():

    st.markdown("### Update Student Result")

    results = get_all_results()

    if results.empty:
        show_info_card(
            "No Results Found",
            "Add results before updating them."
        )
        return

    result_options = {
        (
            f"ID: {row['result_id']} | "
            f"{row['name']} | "
            f"{row['course_name']} | "
            f"{row['marks']}/{row['total_marks']}"
        ): int(row["result_id"])
        for _, row in results.iterrows()
    }

    selected_result = st.selectbox(
        "Select Result",
        list(result_options.keys())
    )

    result_id = result_options[selected_result]

    result = results[
        results["result_id"] == result_id
    ].iloc[0]

    with st.form("update_result_form"):

        total_marks = st.number_input(
            "Total Marks",
            min_value=1.0,
            max_value=1000.0,
            value=float(result["total_marks"])
        )

        marks = st.number_input(
            "Obtained Marks",
            min_value=0.0,
            max_value=float(total_marks),
            value=min(
                float(result["marks"]),
                float(total_marks)
            )
        )

        exam_date = st.date_input(
            "Exam Date",
            value=pd.to_datetime(result["exam_date"]).date()
        )

        submitted = st.form_submit_button(
            "Update Result",
            use_container_width=True
        )

        if submitted:

            error = validate_result(marks, total_marks)

            if error:
                show_error_message(error)

            else:
                success, message = update_result(
                    result_id,
                    marks,
                    total_marks,
                    exam_date
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_delete_result():

    st.markdown("### Delete Student Result")

    results = get_all_results()

    if results.empty:
        show_info_card(
            "No Results Found",
            "There are no results to delete."
        )
        return

    result_options = {
        (
            f"ID: {row['result_id']} | "
            f"{row['name']} | {row['course_name']}"
        ): int(row["result_id"])
        for _, row in results.iterrows()
    }

    selected_result = st.selectbox(
        "Select Result to Delete",
        list(result_options.keys()),
        key="delete_result_id"
    )

    result_id = result_options[selected_result]

    confirm = st.checkbox(
        "I confirm that I want to delete this result."
    )

    if st.button(
        "Delete Result",
        disabled=not confirm,
        type="primary"
    ):

        success, message = delete_result(result_id)

        if success:
            show_success_message(message)
            st.rerun()
        else:
            show_error_message(message)


def show_result_analytics():

    st.markdown("### Academic Performance Analytics")

    results = get_all_results()

    if results.empty:
        show_info_card(
            "No Analytics Available",
            "Add student results to see performance analytics."
        )
        return

    total_results = len(results)
    average_marks = results["percentage"].mean()
    passed = int((results["status"] == "Pass").sum())
    failed = int((results["status"] == "Fail").sum())

    pass_percentage = (passed / total_results) * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Results", total_results)
    col2.metric("Average %", f"{average_marks:.2f}%")
    col3.metric("Passed", passed)
    col4.metric("Failed", failed)

    st.markdown("#### Pass Percentage")

    st.progress(
        int(pass_percentage),
        text=f"{pass_percentage:.2f}% Students Passed"
    )

    st.markdown("#### Top Performing Students")

    top_students = (
        results.groupby("name", as_index=False)
        .agg(
            average_percentage=("percentage", "mean"),
            exams=("result_id", "count")
        )
        .sort_values(
            "average_percentage",
            ascending=False
        )
        .head(10)
    )

    top_students["average_percentage"] = (
        top_students["average_percentage"].round(2)
    )

    st.dataframe(
        top_students,
        use_container_width=True,
        hide_index=True
    )


def show_results():

    show_section_heading(
        "Results Management",
        "Manage exam marks, grades and academic performance"
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Add Result",
        "View Results",
        "Update Result",
        "Delete Result",
        "Analytics"
    ])

    with tab1:
        show_add_result()

    with tab2:
        show_view_results()

    with tab3:
        show_update_result()

    with tab4:
        show_delete_result()

    with tab5:
        show_result_analytics()

