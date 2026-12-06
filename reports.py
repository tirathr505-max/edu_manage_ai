
"""
EduManage AI - Student Reports

Generates CSV and PDF reports for
student academic performance.
"""

import os
import pandas as pd
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# Report Directory

REPORT_DIR = "generated_reports"

os.makedirs(REPORT_DIR, exist_ok=True)


def export_csv(data, filename="student_report.csv"):
    """Export student data into CSV format."""

    if data is None or data.empty:
        raise ValueError("No data available to export.")

    file_path = os.path.join(REPORT_DIR, filename)

    data.to_csv(file_path, index=False)

    return file_path


def generate_performance_report(data):
    """Generate student performance PDF report."""

    if data is None or data.empty:
        raise ValueError("No student data available.")

    filename = (
        f"performance_report_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    file_path = os.path.join(REPORT_DIR, filename)

    document = SimpleDocTemplate(
        file_path,
        pagesize=landscape(A4),
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=15 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    elements = []

    # Report Title

    elements.append(
        Paragraph(
            "<b>EduManage AI - Student Performance Report</b>",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 10))

    elements.append(
        Paragraph(
            f"Generated on: {datetime.now().strftime('%d-%m-%Y %H:%M')}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    # Prepare Table Data

    df = data.copy()

    columns = [
        col for col in
        ["student_id", "name", "course_name", "marks", "grade", "result", "rank"]
        if col in df.columns
    ]

    if not columns:
        columns = list(df.columns)

    table_data = [columns]

    for _, row in df[columns].iterrows():
        table_data.append([
            str(value) for value in row.tolist()
        ])

    # Create PDF Table

    table = Table(
        table_data,
        repeatRows=1
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4F46E5")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#EEF2FF")]),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ("TOPPADDING", (0, 0), (-1, -1), 8)
        ])
    )

    elements.append(table)

    # Build PDF

    document.build(elements)

    return file_path


def generate_topper_report(data, limit=10):
    """Generate report containing top students."""

    if data is None or data.empty:
        raise ValueError("No student data available.")

    if "marks" not in data.columns:
        raise ValueError("Marks column is required.")

    top_students = data.copy()

    top_students["marks"] = pd.to_numeric(
        top_students["marks"], errors="coerce"
    )

    top_students = (
        top_students.dropna(subset=["marks"])
        .sort_values("marks", ascending=False)
        .head(limit)
        .reset_index(drop=True)
    )

    return generate_performance_report(top_students)


def generate_attendance_csv(data):
    """Export attendance report."""

    if data is None or data.empty:
        raise ValueError("No attendance data available.")

    return export_csv(
        data,
        "attendance_report.csv"
    )


def generate_grade_csv(data):
    """Export grade distribution report."""

    if data is None or data.empty:
        raise ValueError("No grade data available.")

    return export_csv(
        data,
        "grade_report.csv"
    )


