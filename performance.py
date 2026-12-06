
"""
EduManage AI - Advanced Performance Analysis

Analyzes student marks, grades, rankings,
subject performance and academic progress.
"""

import pandas as pd
import numpy as np


PASSING_MARKS = 40


def calculate_grade(marks):
    """Calculate student grade."""

    if pd.isna(marks):
        return "N/A"

    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 40:
        return "D"

    return "F"


def get_performance_category(marks):
    """Identify academic performance category."""

    if pd.isna(marks):
        return "Unknown"

    if marks >= 90:
        return "Excellent"
    elif marks >= 75:
        return "Very Good"
    elif marks >= 60:
        return "Good"
    elif marks >= 40:
        return "Average"

    return "Needs Improvement"


def analyze_performance(data):
    """
    Analyze overall academic performance.

    Required columns:
        name
        marks
    """

    if data is None or data.empty:
        return pd.DataFrame()

    required = {"name", "marks"}

    if not required.issubset(data.columns):
        raise ValueError(
            "Data must contain name and marks columns."
        )

    df = data.copy()

    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )

    df = df.dropna(subset=["marks"])

    if df.empty:
        return pd.DataFrame()

    if not df["marks"].between(0, 100).all():
        raise ValueError("Marks must be between 0 and 100.")

    # Grade Calculation
    df["grade"] = df["marks"].apply(calculate_grade)

    # Performance Category
    df["performance"] = df["marks"].apply(
        get_performance_category
    )

    # Pass / Fail Status
    df["result"] = np.where(
        df["marks"] >= PASSING_MARKS,
        "Pass",
        "Fail"
    )

    # Student Ranking
    df["rank"] = (
        df["marks"]
        .rank(method="min", ascending=False)
        .astype(int)
    )

    return df.sort_values("rank").reset_index(drop=True)


def get_topper(data, limit=5):
    """Return top-performing students."""

    result = analyze_performance(data)

    if result.empty:
        return result

    return result.head(limit)


def get_weak_students(data):
    """Find students who need academic improvement."""

    result = analyze_performance(data)

    if result.empty:
        return result

    return result[
        result["marks"] < PASSING_MARKS
    ].copy()


def get_grade_summary(data):
    """Generate grade-wise student count."""

    result = analyze_performance(data)

    if result.empty:
        return pd.Series(dtype=int)

    return result["grade"].value_counts().sort_index()


def get_subject_performance(data):
    """
    Calculate average marks for each course.

    Required columns:
        course_name
        marks
    """

    if data is None or data.empty:
        return pd.DataFrame()

    required = {"course_name", "marks"}

    if not required.issubset(data.columns):
        return pd.DataFrame()

    df = data.copy()

    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )

    df = df.dropna(subset=["marks"])

    if df.empty:
        return pd.DataFrame()

    return (
        df.groupby("course_name")
        .agg(
            average_marks=("marks", "mean"),
            highest_marks=("marks", "max"),
            lowest_marks=("marks", "min"),
            total_students=("marks", "count")
        )
        .round(2)
        .reset_index()
    )


def get_improvement_suggestions(marks):
    """Generate rule-based academic suggestions."""

    if pd.isna(marks):
        return "Marks are unavailable. Complete the assessment."

    if marks < 40:
        return (
            "Needs improvement. Focus on basic concepts "
            "and practice daily."
        )

    elif marks < 60:
        return (
            "Practice more questions and revise weak topics."
        )

    elif marks < 75:
        return (
            "Good progress. Improve accuracy and consistency."
        )

    elif marks < 90:
        return (
            "Very good performance. Practice advanced topics."
        )

    return (
        "Excellent performance. Maintain consistency "
        "and explore advanced concepts."
    )


