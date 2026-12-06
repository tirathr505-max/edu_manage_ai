
"""
EduManage AI - Student Management Module

Features:
- Add students
- View students
- Search students
- Update student records
- Delete students
- Export student records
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


def get_all_students():
    """Fetch all student records from MySQL."""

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
                phone,
                gender,
                age,
                city,
                admission_date
            FROM students
            ORDER BY student_id DESC
        """

        cursor.execute(query)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Unable to load students: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def add_student(name, email, phone, gender, age, city, admission_date):
    """Insert a new student into the database."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            INSERT INTO students
            (name, email, phone, gender, age, city, admission_date)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            name,
            email,
            phone,
            gender,
            age,
            city,
            admission_date
        )

        cursor.execute(query, values)
        connection.commit()

        return True, "Student added successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Error adding student: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def update_student(student_id, name, email, phone, gender, age, city):
    """Update an existing student."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE students
            SET
                name = %s,
                email = %s,
                phone = %s,
                gender = %s,
                age = %s,
                city = %s
            WHERE student_id = %s
        """

        values = (
            name,
            email,
            phone,
            gender,
            age,
            city,
            student_id
        )

        cursor.execute(query, values)
        connection.commit()

        if cursor.rowcount == 0:
            return False, "Student not found or no changes made."

        return True, "Student updated successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Error updating student: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def delete_student(student_id):
    """Delete a student from the database."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Student not found."

        return True, "Student deleted successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Error deleting student: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def validate_student(name, email, age):
    """Validate student form details."""

    if not name.strip():
        return "Student name is required."

    if "@" not in email or "." not in email:
        return "Please enter a valid email address."

    if age < 1 or age > 100:
        return "Age must be between 1 and 100."

    return None


def show_add_student():

    st.markdown("### Add New Student")

    with st.form("add_student_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input("Full Name *")
            email = st.text_input("Email Address *")
            phone = st.text_input("Phone Number")

            gender = st.selectbox(
                "Gender",
                ["Male", "Female", "Other"]
            )

        with col2:
            age = st.number_input(
                "Age *",
                min_value=1,
                max_value=100,
                value=18
            )

            city = st.text_input("City")

            admission_date = st.date_input(
                "Admission Date"
            )

        submitted = st.form_submit_button(
            "Add Student",
            use_container_width=True
        )

        if submitted:

            error = validate_student(name, email, age)

            if error:
                show_error_message(error)

            else:
                success, message = add_student(
                    name.strip(),
                    email.strip(),
                    phone.strip(),
                    gender,
                    age,
                    city.strip(),
                    admission_date
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_view_students():

    st.markdown("### All Student Records")

    students = get_all_students()

    if students.empty:
        show_info_card(
            "No Students Available",
            "Please add students to see their records."
        )
        return

    search = st.text_input(
        "Search by name, email or city",
        key="student_search"
    )

    if search:
        mask = students.astype(str).apply(
            lambda column: column.str.contains(
                search,
                case=False,
                na=False
            )
        ).any(axis=1)

        students = students[mask]

    st.metric("Students Found", len(students))

    st.dataframe(
        students,
        use_container_width=True,
        hide_index=True
    )

    csv_data = students.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Student CSV",
        data=csv_data,
        file_name="student_records.csv",
        mime="text/csv"
    )


def show_update_student():

    st.markdown("### Update Student Details")

    students = get_all_students()

    if students.empty:
        show_info_card(
            "No Students Found",
            "Add a student before updating records."
        )
        return

    student_ids = students["student_id"].tolist()

    selected_id = st.selectbox(
        "Select Student ID",
        student_ids,
        key="update_student_id"
    )

    student = students[
        students["student_id"] == selected_id
    ].iloc[0]

    with st.form("update_student_form"):

        col1, col2 = st.columns(2)

        with col1:
            name = st.text_input(
                "Full Name",
                value=str(student["name"])
            )

            email = st.text_input(
                "Email",
                value=str(student["email"])
            )

            phone = st.text_input(
                "Phone",
                value=str(student["phone"] or "")
            )

        with col2:
            gender_options = ["Male", "Female", "Other"]

            current_gender = student["gender"]

            gender_index = (
                gender_options.index(current_gender)
                if current_gender in gender_options
                else 0
            )

            gender = st.selectbox(
                "Gender",
                gender_options,
                index=gender_index
            )

            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=int(student["age"] or 18)
            )

            city = st.text_input(
                "City",
                value=str(student["city"] or "")
            )

        submitted = st.form_submit_button(
            "Update Student",
            use_container_width=True
        )

        if submitted:

            error = validate_student(name, email, age)

            if error:
                show_error_message(error)

            else:
                success, message = update_student(
                    selected_id,
                    name.strip(),
                    email.strip(),
                    phone.strip(),
                    gender,
                    age,
                    city.strip()
                )

                if success:
                    show_success_message(message)
                else:
                    show_error_message(message)


def show_delete_student():

    st.markdown("### Delete Student")

    students = get_all_students()

    if students.empty:
        show_info_card(
            "No Students Found",
            "There are no student records to delete."
        )
        return

    selected_id = st.selectbox(
        "Select Student ID to Delete",
        students["student_id"].tolist(),
        key="delete_student_id"
    )

    student = students[
        students["student_id"] == selected_id
    ].iloc[0]

    st.warning(
        f"You are about to delete: {student['name']}"
    )

    confirm = st.checkbox(
        "I confirm that I want to delete this student."
    )

    if st.button(
        "Delete Student",
        type="primary",
        disabled=not confirm
    ):

        success, message = delete_student(selected_id)

        if success:
            show_success_message(message)
            st.rerun()
        else:
            show_error_message(message)


def show_students():

    show_section_heading(
        "Student Management",
        "Add, view, update, search and delete student records"
    )

    tab1, tab2, tab3, tab4 = st.tabs([
        "Add Student",
        "View Students",
        "Update Student",
        "Delete Student"
    ])

    with tab1:
        show_add_student()

    with tab2:
        show_view_students()

    with tab3:
        show_update_student()

    with tab4:
        show_delete_student()

