
"""
EduManage AI - Data Export Module

Exports project data into CSV, Excel and PDF formats.
"""

import os
import pandas as pd

from datetime import datetime
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# Export folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

EXPORT_DIR = os.path.join(BASE_DIR, "exports")

os.makedirs(EXPORT_DIR, exist_ok=True)


def get_export_path(filename):
    """Generate a unique export file path."""

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    name, extension = os.path.splitext(filename)

    safe_name = "".join(
        char if char.isalnum() or char in "_-" else "_"
        for char in name
    )

    return os.path.join(
        EXPORT_DIR,
        f"{safe_name}_{timestamp}{extension}"
    )


def export_csv(data, filename="report.csv"):
    """Export DataFrame to CSV."""

    try:
        if data is None or data.empty:
            return None

        file_path = get_export_path(filename)

        data.to_csv(
            file_path,
            index=False,
            encoding="utf-8-sig"
        )

        return file_path

    except Exception as error:
        print(f"CSV Export Error: {error}")
        return None


def export_excel(data, filename="report.xlsx"):
    """Export DataFrame to Excel."""

    try:
        if data is None or data.empty:
            return None

        file_path = get_export_path(filename)

        data.to_excel(
            file_path,
            index=False,
            engine="openpyxl"
        )

        return file_path

    except Exception as error:
        print(f"Excel Export Error: {error}")
        return None


def export_multiple_sheets(sheets, filename="complete_report.xlsx"):
    """
    Export multiple DataFrames into separate Excel sheets.

    Example:
    sheets = {
        "Students": students_df,
        "Attendance": attendance_df
    }
    """

    try:
        if not sheets:
            return None

        file_path = get_export_path(filename)

        with pd.ExcelWriter(
            file_path,
            engine="openpyxl"
        ) as writer:

            for sheet_name, data in sheets.items():

                if data is None:
                    continue

                sheet_name = str(sheet_name)[:31]

                data.to_excel(
                    writer,
                    sheet_name=sheet_name,
                    index=False
                )

        return file_path

    except Exception as error:
        print(f"Multi-sheet Export Error: {error}")
        return None


def export_pdf(data, filename="report.pdf", title="EduManage AI Report"):
    """Export DataFrame to a formatted PDF report."""

    try:
        if data is None or data.empty:
            return None

        file_path = get_export_path(filename)

        page_size = A4

        if len(data.columns) > 5:
            page_size = landscape(A4)

        document = SimpleDocTemplate(
            file_path,
            pagesize=page_size,
            rightMargin=25,
            leftMargin=25,
            topMargin=30,
            bottomMargin=30
        )

        styles = getSampleStyleSheet()

        elements = []

        elements.append(
            Paragraph(title, styles["Title"])
        )

        elements.append(Spacer(1, 12))

        elements.append(
            Paragraph(
                f"Generated: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
                styles["Normal"]
            )
        )

        elements.append(Spacer(1, 15))

        # Convert DataFrame into table data
        table_data = [
            [str(column) for column in data.columns]
        ]

        for row in data.fillna("").itertuples(index=False, name=None):
            table_data.append([
                str(value)[:80] for value in row
            ])

        table = Table(
            table_data,
            repeatRows=1
        )

        table.setStyle(
            TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#312E81")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [
                    colors.white,
                    colors.HexColor("#EEF2FF")
                ]),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
            ])
        )

        elements.append(table)

        document.build(elements)

        return file_path

    except Exception as error:
        print(f"PDF Export Error: {error}")
        return None


def export_student_report(data):
    """Export student records."""

    return export_csv(
        data,
        "student_report.csv"
    )


def export_attendance_report(data):
    """Export attendance records."""

    return export_excel(
        data,
        "attendance_report.xlsx"
    )


def export_fees_report(data):
    """Export fee records."""

    return export_pdf(
        data,
        "fees_report.pdf",
        "Student Fees Report"
    )


def export_results_report(data):
    """Export examination results."""

    return export_pdf(
        data,
        "results_report.pdf",
        "Student Results Report"
    )


def export_complete_report(sheets):
    """Export complete project data into one Excel workbook."""

    return export_multiple_sheets(
        sheets,
        "edumanage_complete_report.xlsx"
    )


def get_export_files():
    """Return all generated export files."""

    if not os.path.exists(EXPORT_DIR):
        return []

    return sorted(
        [
            filename
            for filename in os.listdir(EXPORT_DIR)
            if os.path.isfile(os.path.join(EXPORT_DIR, filename))
        ],
        reverse=True
    )


