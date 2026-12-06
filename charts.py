
"""
EduManage AI - Analytics Charts

Professional data visualization using Matplotlib,
Pandas and NumPy.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np


# Professional Chart Theme

BACKGROUND = "#0B1220"
CARD_COLOR = "#111827"
TEXT_COLOR = "#FFFFFF"
PRIMARY_COLOR = "#8B5CF6"
SECONDARY_COLOR = "#06B6D4"


def apply_chart_theme(ax):
    """Apply professional dark theme to charts."""

    ax.set_facecolor(CARD_COLOR)

    ax.tick_params(colors=TEXT_COLOR)

    ax.xaxis.label.set_color(TEXT_COLOR)
    ax.yaxis.label.set_color(TEXT_COLOR)

    ax.title.set_color(TEXT_COLOR)

    for spine in ax.spines.values():
        spine.set_color("#334155")

    ax.grid(
        axis="y",
        linestyle="--",
        alpha=0.2,
        color="white"
    )


def create_performance_chart(data):
    """Create student performance bar chart."""

    if data is None or data.empty:
        return None

    if not {"name", "marks"}.issubset(data.columns):
        return None

    df = data.copy()
    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )
    df = df.dropna(subset=["marks"])

    if df.empty:
        return None

    fig, ax = plt.subplots(figsize=(10, 5))

    fig.patch.set_facecolor(BACKGROUND)

    colors = [
        PRIMARY_COLOR if mark >= 75
        else SECONDARY_COLOR if mark >= 40
        else "#EF4444"
        for mark in df["marks"]
    ]

    bars = ax.bar(
        df["name"],
        df["marks"],
        color=colors,
        width=0.65
    )

    ax.axhline(
        y=40,
        color="#F59E0B",
        linestyle="--",
        label="Passing Marks"
    )

    ax.set_title(
        "Student Academic Performance",
        fontsize=16,
        fontweight="bold",
        pad=20
    )

    ax.set_xlabel("Students")
    ax.set_ylabel("Marks")

    ax.set_ylim(0, 110)

    ax.tick_params(axis="x", rotation=35)

    apply_chart_theme(ax)

    ax.legend(facecolor=CARD_COLOR, labelcolor=TEXT_COLOR)

    fig.tight_layout()

    return fig


def create_grade_chart(grade_distribution):
    """Create grade distribution pie chart."""

    if not grade_distribution:
        return None

    labels = list(grade_distribution.keys())
    values = list(grade_distribution.values())

    fig, ax = plt.subplots(figsize=(7, 6))

    fig.patch.set_facecolor(BACKGROUND)
    ax.set_facecolor(BACKGROUND)

    colors = [
        "#8B5CF6",
        "#06B6D4",
        "#10B981",
        "#F59E0B",
        "#F97316",
        "#EF4444"
    ]

    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90,
        colors=colors[:len(values)],
        wedgeprops={"edgecolor": BACKGROUND}
    )

    for text in texts:
        text.set_color(TEXT_COLOR)

    for text in autotexts:
        text.set_color(TEXT_COLOR)
        text.set_fontweight("bold")

    ax.set_title(
        "Student Grade Distribution",
        color=TEXT_COLOR,
        fontsize=15,
        fontweight="bold"
    )

    fig.tight_layout()

    return fig


def create_attendance_chart(data):
    """Create attendance comparison chart."""

    if data is None or data.empty:
        return None

    if not {"status"}.issubset(data.columns):
        return None

    attendance = data["status"].value_counts()

    if attendance.empty:
        return None

    fig, ax = plt.subplots(figsize=(8, 5))

    fig.patch.set_facecolor(BACKGROUND)

    colors = [
        "#10B981" if status == "Present"
        else "#EF4444" if status == "Absent"
        else "#F59E0B"
        for status in attendance.index
    ]

    ax.bar(
        attendance.index,
        attendance.values,
        color=colors,
        width=0.5
    )

    ax.set_title(
        "Attendance Overview",
        fontsize=16,
        fontweight="bold"
    )

    ax.set_xlabel("Attendance Status")
    ax.set_ylabel("Number of Records")

    apply_chart_theme(ax)

    fig.tight_layout()

    return fig


def create_subject_chart(data):
    """Create subject-wise average marks chart."""

    if data is None or data.empty:
        return None

    required = {"course_name", "marks"}

    if not required.issubset(data.columns):
        return None

    df = data.copy()

    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )

    df = df.dropna(subset=["marks"])

    if df.empty:
        return None

    subject_data = (
        df.groupby("course_name")["marks"]
        .mean()
        .sort_values(ascending=False)
    )

    fig, ax = plt.subplots(figsize=(9, 5))

    fig.patch.set_facecolor(BACKGROUND)

    ax.bar(
        subject_data.index,
        subject_data.values,
        color=SECONDARY_COLOR,
        width=0.6
    )

    ax.set_title(
        "Subject-wise Average Performance",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Courses")
    ax.set_ylabel("Average Marks")

    ax.set_ylim(0, 110)

    apply_chart_theme(ax)

    fig.tight_layout()

    return fig


def create_admission_chart(data):
    """Create monthly student admission chart."""

    if data is None or data.empty:
        return None

    required = {"admission_date"}

    if not required.issubset(data.columns):
        return None

    df = data.copy()

    df["admission_date"] = pd.to_datetime(
        df["admission_date"], errors="coerce"
    )

    df = df.dropna(subset=["admission_date"])

    if df.empty:
        return None

    monthly = (
        df.groupby(df["admission_date"].dt.to_period("M"))
        .size()
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    fig.patch.set_facecolor(BACKGROUND)

    ax.plot(
        monthly.index.astype(str),
        monthly.values,
        marker="o",
        linewidth=3,
        color=PRIMARY_COLOR
    )

    ax.fill_between(
        range(len(monthly)),
        monthly.values,
        alpha=0.15,
        color=PRIMARY_COLOR
    )

    ax.set_title(
        "Monthly Student Admissions",
        fontsize=15,
        fontweight="bold"
    )

    ax.set_xlabel("Month")
    ax.set_ylabel("New Admissions")

    ax.tick_params(axis="x", rotation=35)

    apply_chart_theme(ax)

    fig.tight_layout()

    return fig

