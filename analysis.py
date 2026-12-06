
"""
EduManage AI - Student Analytics

This module analyzes student academic performance
using Pandas and NumPy.
"""

import pandas as pd
import numpy as np


def analyze_student_performance(data):
    """
    Analyze student academic performance.

    Parameters:
        data (DataFrame): Student result data.

    Returns:
        dict: Student performance statistics.
    """

    if data is None or data.empty:
        return {
            "total_students": 0,
            "average_marks": 0,
            "highest_marks": 0,
            "lowest_marks": 0,
            "pass_percentage": 0,
            "top_students": pd.DataFrame()
        }

    df = data.copy()

    required_columns = ["name", "marks"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Missing required column: {column}"
            )

    df["marks"] = pd.to_numeric(
        df["marks"], errors="coerce"
    )

    df = df.dropna(subset=["marks"])

    if df.empty:
        return {
            "total_students": 0,
            "average_marks": 0,
            "highest_marks": 0,
            "lowest_marks": 0,
            "pass_percentage": 0,
            "top_students": pd.DataFrame()
        }

    marks = df["marks"].to_numpy()

    total_students = len(df)

    average_marks = round(float(np.mean(marks)), 2)

    highest_marks = round(float(np.max(marks)), 2)

    lowest_marks = round(float(np.min(marks)), 2)

    passed_students = int(np.sum(marks >= 40))

    pass_percentage = round(
        (passed_students / total_students) * 100, 2
    )

    # Grade Calculation

    def calculate_grade(mark):
        if mark >= 90:
            return "A+"
        elif mark >= 80:
            return "A"
        elif mark >= 70:
            return "B"
        elif mark >= 60:
            return "C"
        elif mark >= 40:
            return "D"
        return "F"

    df["grade"] = df["marks"].apply(calculate_grade)

    # Top 5 Students

    top_students = df.nlargest(
        5, "marks"
    ).reset_index(drop=True)

    # Grade Distribution

    grade_distribution = (
        df["grade"].value_counts().to_dict()
    )

    return {
        "total_students": total_students,
        "average_marks": average_marks,
        "highest_marks": highest_marks,
        "lowest_marks": lowest_marks,
        "passed_students": passed_students,
        "failed_students": total_students - passed_students,
        "pass_percentage": pass_percentage,
        "grade_distribution": grade_distribution,
        "top_students": top_students,
        "analyzed_data": df
    }


def get_student_statistics(data):
    """
    Generate detailed statistical information.
    """

    if data is None or data.empty or "marks" not in data.columns:
        return None

    marks = pd.to_numeric(
        data["marks"], errors="coerce"
    ).dropna()

    if marks.empty:
        return None

    return {
        "mean": round(float(marks.mean()), 2),
        "median": round(float(marks.median()), 2),
        "standard_deviation": round(float(marks.std()), 2),
        "variance": round(float(marks.var()), 2)
    }

