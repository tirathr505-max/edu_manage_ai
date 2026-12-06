
"""
EduManage AI - Fees Management Module

Features:
- Add student fees
- Track paid and pending fees
- Update payment status
- View fee records
- Calculate total collection
- Export fee records to CSV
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
    """Fetch students for fee management."""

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


def add_fee(student_id, amount, payment_status, payment_date):
    """Add a new fee record."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        if payment_status == "Paid":
            query = """
                INSERT INTO fees
                (student_id, amount, payment_status, payment_date)
                VALUES (%s, %s, %s, %s)
            """

            values = (
                student_id,
                amount,
                payment_status,
                payment_date
            )

        else:
            query = """
                INSERT INTO fees
                (student_id, amount, payment_status, payment_date)
                VALUES (%s, %s, %s, NULL)
            """

            values = (
                student_id,
                amount,
                payment_status,
                None
            )

        cursor.execute(query, values)
        connection.commit()

        return True, "Fee record added successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Fee insertion error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_all_fees():
    """Fetch all fee records."""

    connection = get_connection()

    if connection is None:
        return pd.DataFrame()

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                f.fee_id,
                f.student_id,
                s.name,
                f.amount,
                f.payment_status,
                f.payment_date
            FROM fees f
            INNER JOIN students s
                ON f.student_id = s.student_id
            ORDER BY f.fee_id DESC
        """

        cursor.execute(query)

        return pd.DataFrame(cursor.fetchall())

    except Exception as error:
        st.error(f"Fee loading error: {error}")
        return pd.DataFrame()

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def update_fee_status(fee_id, payment_status, payment_date):
    """Update fee payment status."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        query = """
            UPDATE fees
            SET
                payment_status = %s,
                payment_date = %s
            WHERE fee_id = %s
        """

        cursor.execute(
            query,
            (payment_status, payment_date, fee_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Fee record not found or unchanged."

        return True, "Payment status updated successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Payment update error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def delete_fee(fee_id):
    """Delete a fee record."""

    connection = get_connection()

    if connection is None:
        return False, "Database connection failed."

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM fees WHERE fee_id = %s",
            (fee_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            return False, "Fee record not found."

        return True, "Fee record deleted successfully!"

    except Exception as error:
        connection.rollback()
        return False, f"Fee deletion error: {error}"

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def get_fee_summary():
    """Calculate fee collection statistics."""

    connection = get_connection()

    if connection is None:
        return {
            "total_fees": 0,
            "paid_fees": 0,
            "pending_fees": 0,
            "paid_records": 0,
            "pending_records": 0
        }

    cursor = None

    try:
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                COALESCE(SUM(amount), 0) AS total_fees,

                COALESCE(
                    SUM(
                        CASE
                            WHEN payment_status = 'Paid'
                            THEN amount ELSE 0
                        END
                    ), 0
                ) AS paid_fees,

                COALESCE(
                    SUM(
                        CASE
                            WHEN payment_status = 'Pending'
                            THEN amount ELSE 0
                        END
                    ), 0
                ) AS pending_fees,

                SUM(payment_status = 'Paid') AS paid_records,

                SUM(payment_status = 'Pending') AS pending_records

            FROM fees
        """

        cursor.execute(query)
        result = cursor.fetchone()

        return {
            "total_fees": float(result["total_fees"] or 0),
            "paid_fees": float(result["paid_fees"] or 0),
            "pending_fees": float(result["pending_fees"] or 0),
            "paid_records": result["paid_records"] or 0,
            "pending_records": result["pending_records"] or 0
        }

    except Exception as error:
        st.error(f"Fee summary error: {error}")

        return {
            "total_fees": 0,
            "paid_fees": 0,
            "pending_fees": 0,
            "paid_records": 0,
            "pending_records": 0
        }

    finally:
        if cursor is not None:
            cursor.close()

        close_connection(connection)


def show_add_fee():

    st.markdown("### Add Student Fee")

    students = get_students()

    if students.empty:
        show_info_card(
            "No Students Found",
            "Please add students before creating fee records."
        )
        return

    student_options = {
        f"{row['name']} (ID: {row['student_id']})":
        int(row["student_id"])
        for _, row in students.iterrows()
    }

    with st.form("add_fee_form"):

        selected_student = st.selectbox(
            "Select Student",
            list(student_options.keys())
        )

        amount = st.number_input(
            "Fee Amount (₹)",
            min_value=1.0,
            value=5000.0,
            step=500.0
        )

        payment_status = st.selectbox(
            "Payment Status",
            ["Pending", "Paid"]
        )

        payment_date = st.date_input(
            "Payment Date"
        )

        submitted = st.form_submit_button(
            "Save Fee Record",
            use_container_width=True
        )

        if submitted:

            student_id = student_options[selected_student]

            success, message = add_fee(
                student_id,
                amount,
                payment_status,
                payment_date
            )

            if success:
                show_success_message(message)
            else:
                show_error_message(message)


def show_view_fees():

    st.markdown("### All Fee Records")

    fees = get_all_fees()

    if fees.empty:
        show_info_card(
            "No Fee Records Found",
            "Add fee records to see payment details."
        )
        return

    search = st.text_input(
        "Search Student",
        placeholder="Enter student name",
        key="fee_search"
    )

    if search:
        fees = fees[
            fees["name"].str.contains(
                search,
                case=False,
                na=False
            )
        ]

    status_filter = st.selectbox(
        "Filter Payment Status",
        ["All", "Paid", "Pending"]
    )

    if status_filter != "All":
        fees = fees[
            fees["payment_status"] == status_filter
        ]

    st.metric("Fee Records Found", len(fees))

    st.dataframe(
        fees,
        use_container_width=True,
        hide_index=True
    )

    csv_data = fees.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Fees CSV",
        data=csv_data,
        file_name="student_fees.csv",
        mime="text/csv"
    )


def show_update_fee():

    st.markdown("### Update Payment Status")

    fees = get_all_fees()

    if fees.empty:
        show_info_card(
            "No Fee Records",
            "Add fee records before updating payment status."
        )
        return

    fee_options = {
        (
            f"Fee ID: {row['fee_id']} | "
            f"{row['name']} | "
            f"₹{row['amount']} | "
            f"{row['payment_status']}"
        ): int(row["fee_id"])
        for _, row in fees.iterrows()
    }

    selected_fee = st.selectbox(
        "Select Fee Record",
        list(fee_options.keys())
    )

    fee_id = fee_options[selected_fee]

    current_status = fees.loc[
        fees["fee_id"] == fee_id,
        "payment_status"
    ].iloc[0]

    new_status = st.selectbox(
        "New Payment Status",
        ["Paid", "Pending"],
        index=["Paid", "Pending"].index(current_status)
    )

    payment_date = st.date_input(
        "Payment Date",
        disabled=(new_status == "Pending")
    )

    if st.button(
        "Update Payment",
        use_container_width=True
    ):

        if new_status == "Paid":
            selected_date = payment_date
        else:
            selected_date = None

        success, message = update_fee_status(
            fee_id,
            new_status,
            selected_date
        )

        if success:
            show_success_message(message)
        else:
            show_error_message(message)


def show_delete_fee():

    st.markdown("### Delete Fee Record")

    fees = get_all_fees()

    if fees.empty:
        show_info_card(
            "No Fee Records",
            "There are no fee records to delete."
        )
        return

    fee_options = {
        f"ID: {row['fee_id']} | {row['name']} | ₹{row['amount']}":
        int(row["fee_id"])
        for _, row in fees.iterrows()
    }

    selected_fee = st.selectbox(
        "Select Fee Record",
        list(fee_options.keys()),
        key="delete_fee_id"
    )

    fee_id = fee_options[selected_fee]

    confirm = st.checkbox(
        "I confirm that I want to delete this fee record."
    )

    if st.button(
        "Delete Fee Record",
        disabled=not confirm,
        type="primary"
    ):

        success, message = delete_fee(fee_id)

        if success:
            show_success_message(message)
            st.rerun()
        else:
            show_error_message(message)


def show_fee_analytics():

    st.markdown("### Fee Collection Analytics")

    summary = get_fee_summary()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Fees",
        f"₹{summary['total_fees']:,.2f}"
    )

    col2.metric(
        "Collected Fees",
        f"₹{summary['paid_fees']:,.2f}"
    )

    col3.metric(
        "Pending Fees",
        f"₹{summary['pending_fees']:,.2f}"
    )

    col4, col5 = st.columns(2)

    col4.metric(
        "Paid Records",
        summary["paid_records"]
    )

    col5.metric(
        "Pending Records",
        summary["pending_records"]
    )

    if summary["total_fees"] > 0:

        collection_percentage = (
            summary["paid_fees"] /
            summary["total_fees"]
        ) * 100

        st.markdown("#### Collection Progress")

        st.progress(
            int(collection_percentage),
            text=f"{collection_percentage:.2f}% Fees Collected"
        )


def show_fees():

    show_section_heading(
        "Fees Management",
        "Manage student payments, pending fees and collection reports"
    )

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "Add Fee",
        "View Fees",
        "Update Payment",
        "Delete Fee",
        "Analytics"
    ])

    with tab1:
        show_add_fee()

    with tab2:
        show_view_fees()

    with tab3:
        show_update_fee()

    with tab4:
        show_delete_fee()

    with tab5:
        show_fee_analytics()

