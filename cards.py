
"""
EduManage AI - Modern Dashboard Cards
Native Streamlit UI Components
"""

import streamlit as st


# =====================================================
# COLOR THEME
# =====================================================

CARD_COLORS = {
    "blue": "#38BDF8",
    "purple": "#A78BFA",
    "green": "#34D399",
    "orange": "#FBBF24",
    "pink": "#F472B6",
    "red": "#FB7185"
}


# =====================================================
# SINGLE METRIC CARD
# =====================================================

def show_metric_card(
    title,
    value,
    icon="📊",
    color="blue",
    delta=None,
    help_text=None
):
    """
    Display one professional metric card.
    Uses only native Streamlit components.
    """

    accent = CARD_COLORS.get(
        color,
        CARD_COLORS["blue"]
    )

    with st.container(border=True):

        st.markdown(
            f"### {icon} {title}"
        )

        st.markdown(
            f"<span style='color:{accent};font-size:30px;font-weight:800'>{value}</span>",
            unsafe_allow_html=True
        )

        if delta is not None:
            st.caption(delta)

        if help_text:
            st.caption(help_text)


# =====================================================
# DASHBOARD METRIC CARDS
# =====================================================

def show_dashboard_cards(
    total_students=0,
    total_courses=0,
    attendance=0,
    fees=0,
    performance=0,
    **kwargs
):
    """
    Display five dashboard metric cards.

    Values should come from the database.
    """

    # Support alternate keyword names
    total_students = kwargs.get(
        "students",
        total_students
    )

    total_courses = kwargs.get(
        "courses",
        total_courses
    )

    attendance = kwargs.get(
        "attendance_percentage",
        attendance
    )

    fees = kwargs.get(
        "total_fees",
        fees
    )

    performance = kwargs.get(
        "average_performance",
        performance
    )

    cards = [
        {
            "title": "Registered Students",
            "value": total_students,
            "icon": "👨‍🎓",
            "color": "blue",
            "description": "Total student records"
        },
        {
            "title": "Available Courses",
            "value": total_courses,
            "icon": "📚",
            "color": "purple",
            "description": "Total active courses"
        },
        {
            "title": "Overall Attendance",
            "value": f"{attendance}%",
            "icon": "📅",
            "color": "green",
            "description": "Attendance percentage"
        },
        {
            "title": "Fees Collected",
            "value": f"₹{fees:,.0f}" if isinstance(fees, (int, float)) else fees,
            "icon": "💰",
            "color": "orange",
            "description": "Total collected fees"
        },
        {
            "title": "Academic Performance",
            "value": f"{performance}%",
            "icon": "🏆",
            "color": "pink",
            "description": "Average student performance"
        }
    ]

    # Five cards in one responsive row
    columns = st.columns(5)

    for column, card in zip(columns, cards):

        with column:

            show_metric_card(
                title=card["title"],
                value=card["value"],
                icon=card["icon"],
                color=card["color"],
                help_text=card["description"]
            )


# =====================================================
# CUSTOM SUMMARY CARDS
# =====================================================

def show_summary_card(
    title,
    value,
    icon="📌",
    description=""
):

    with st.container(border=True):

        st.subheader(f"{icon} {title}")

        st.title(str(value))

        if description:
            st.caption(description)


# =====================================================
# INFORMATION CARD
# =====================================================

def show_info_card(
    title,
    message,
    icon="ℹ️"
):

    with st.container(border=True):

        st.subheader(f"{icon} {title}")

        st.write(message)


# =====================================================
# SUCCESS CARD
# =====================================================

def show_success_card(
    title,
    message
):

    with st.container(border=True):

        st.success(
            f"**{title}**\n\n{message}"
        )


# =====================================================
# WARNING CARD
# =====================================================

def show_warning_card(
    title,
    message
):

    with st.container(border=True):

        st.warning(
            f"**{title}**\n\n{message}"
        )


# =====================================================
# ERROR CARD
# =====================================================

def show_error_card(
    title,
    message
):

    with st.container(border=True):

        st.error(
            f"**{title}**\n\n{message}"
        )
        

