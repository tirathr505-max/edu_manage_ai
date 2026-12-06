
"""
EduManage AI - Animated Navbar

Creates a professional top navigation bar
with welcome message, date and system status.
"""

import streamlit as st
from datetime import datetime


def load_navbar_css():
    """Load navbar styling and animations."""

    st.markdown("""
    <style>

    .navbar-container {
        display: flex;
        align-items: center;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 12px;

        padding: 18px 22px;
        margin-bottom: 22px;

        background: linear-gradient(
            110deg,
            rgba(30, 41, 59, 0.95),
            rgba(49, 46, 129, 0.65),
            rgba(8, 145, 178, 0.25)
        );

        border: 1px solid rgba(139, 92, 246, 0.4);
        border-radius: 16px;

        box-shadow: 0 5px 20px rgba(0,0,0,0.2);

        animation: navbarFade 0.8s ease;
    }

    .navbar-title {
        color: #F8FAFC;
        font-size: 22px;
        font-weight: 800;
        margin: 0;
    }

    .navbar-subtitle {
        color: #94A3B8;
        font-size: 12px;
        margin-top: 5px;
    }

    .navbar-info {
        text-align: right;
        color: #CBD5E1;
        font-size: 13px;
    }

    .navbar-status {
        display: inline-block;
        color: #34D399;
        font-size: 12px;
        font-weight: 700;
        margin-top: 5px;
    }

    .status-dot {
        display: inline-block;
        width: 8px;
        height: 8px;
        background: #10B981;
        border-radius: 50%;
        margin-right: 6px;
        box-shadow: 0 0 10px #10B981;
        animation: statusPulse 1.8s infinite;
    }

    @keyframes navbarFade {
        from {
            opacity: 0;
            transform: translateY(-15px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    @keyframes statusPulse {
        0%, 100% {
            opacity: 1;
            transform: scale(1);
        }

        50% {
            opacity: 0.5;
            transform: scale(1.3);
        }
    }

    </style>
    """, unsafe_allow_html=True)


def show_navbar(
    title="Student Management Dashboard",
    subtitle="Manage students, academics and performance",
    username="Admin"
):
    """
    Display the animated top navbar.

    Parameters:
        title (str): Navbar heading.
        subtitle (str): Navbar description.
        username (str): Current user name.
    """

    load_navbar_css()

    current_date = datetime.now().strftime("%d %B %Y")
    current_time = datetime.now().strftime("%I:%M %p")

    def escape_html(value):
        return (
            str(value)
            .replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
            .replace("'", "&#x27;")
        )

    title = escape_html(title)
    subtitle = escape_html(subtitle)
    username = escape_html(username)

    st.markdown(
        f"""
        <div class="navbar-container">

            <div>
                <h2 class="navbar-title">
                    {title}
                </h2>

                <div class="navbar-subtitle">
                    {subtitle}
                </div>
            </div>

            <div class="navbar-info">

                <div>👤 Welcome, <b>{username}</b></div>

                <div>📅 {current_date} | 🕒 {current_time}</div>

                <div class="navbar-status">
                    <span class="status-dot"></span>
                    System Active
                </div>

            </div>

        </div>
        """,
        unsafe_allow_html=True
    )

