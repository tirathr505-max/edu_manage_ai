
"""
EduManage AI - Reusable UI Components

Contains:
- Animated section headings
- Status badges
- Information cards
- Custom dividers
- Success and error messages
- Reusable buttons
"""

import streamlit as st
import html


def load_ui_css():
    """Load reusable UI styling and animations."""

    st.markdown("""
    <style>

    /* Section Heading */

    .ui-heading {
        color: #F8FAFC;
        font-size: 24px;
        font-weight: 800;
        padding-bottom: 10px;
        margin-bottom: 15px;
        border-bottom: 2px solid #312E81;
        animation: uiFade 0.7s ease;
    }

    /* Section Subtitle */

    .ui-subtitle {
        color: #94A3B8;
        font-size: 13px;
        margin-top: -8px;
        margin-bottom: 18px;
    }

    /* Information Card */

    .ui-info-card {
        background: linear-gradient(
            120deg,
            #1E293B,
            #172554
        );

        border: 1px solid #334155;
        border-left: 4px solid #8B5CF6;

        border-radius: 12px;
        padding: 16px;
        margin: 10px 0;

        color: #E2E8F0;

        animation: uiFade 0.7s ease;
        transition: 0.3s ease;
    }

    .ui-info-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 0 18px rgba(139,92,246,0.2);
    }

    /* Status Badge */

    .ui-badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 700;
        margin: 4px;
    }

    /* Divider */

    .ui-divider {
        height: 1px;
        background: linear-gradient(
            90deg,
            transparent,
            #8B5CF6,
            #06B6D4,
            transparent
        );
        border: none;
        margin: 20px 0;
    }

    /* Animation */

    @keyframes uiFade {
        from {
            opacity: 0;
            transform: translateY(15px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    </style>
    """, unsafe_allow_html=True)


def show_section_heading(title, subtitle=None):
    """Display an animated section heading."""

    load_ui_css()

    st.markdown(
        f'<div class="ui-heading">{html.escape(str(title))}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="ui-subtitle">'
            f'{html.escape(str(subtitle))}</div>',
            unsafe_allow_html=True
        )


def show_info_card(title, message, icon="ℹ️"):
    """Display a reusable information card."""

    load_ui_css()

    st.markdown(
        f"""
        <div class="ui-info-card">
            <h4>{html.escape(str(icon))} {html.escape(str(title))}</h4>
            <p>{html.escape(str(message))}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_status_badge(status):
    """Display a colored badge according to status."""

    load_ui_css()

    status_colors = {
        "active": ("#064E3B", "#34D399"),
        "inactive": ("#334155", "#CBD5E1"),
        "paid": ("#064E3B", "#34D399"),
        "pending": ("#78350F", "#FBBF24"),
        "unpaid": ("#7F1D1D", "#FCA5A5"),
        "pass": ("#064E3B", "#34D399"),
        "fail": ("#7F1D1D", "#FCA5A5"),
        "present": ("#064E3B", "#34D399"),
        "absent": ("#7F1D1D", "#FCA5A5")
    }

    label = str(status).strip()
    background, foreground = status_colors.get(
        label.lower(),
        ("#334155", "#E2E8F0")
    )

    st.markdown(
        f"""
        <span class="ui-badge"
              style="background:{background};color:{foreground};">
            {html.escape(label.title())}
        </span>
        """,
        unsafe_allow_html=True
    )


def show_divider():
    """Display a gradient horizontal divider."""

    load_ui_css()

    st.markdown(
        '<hr class="ui-divider">',
        unsafe_allow_html=True
    )


def show_success_message(message):
    """Display a success notification."""

    st.success(f"✅ {message}")


def show_error_message(message):
    """Display an error notification."""

    st.error(f"❌ {message}")


def show_warning_message(message):
    """Display a warning notification."""

    st.warning(f"⚠️ {message}")


def show_custom_button(label, key=None, help_text=None):
    """
    Display a reusable Streamlit button.

    Returns:
        bool: True when clicked, otherwise False.
    """

    return st.button(
        label,
        key=key,
        help=help_text,
        use_container_width=True
    )


