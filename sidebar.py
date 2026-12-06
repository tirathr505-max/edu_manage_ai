
"""
EduManage AI - Animated Sidebar

Creates a professional sidebar navigation
for the Streamlit Student Management System.
"""

import streamlit as st


def load_sidebar_css():
    """Load sidebar styling and animations."""

    st.markdown("""
    <style>

    /* Sidebar Background */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #0F172A,
            #111827,
            #1E1B4B
        );

        border-right: 1px solid #334155;
    }

    /* Sidebar Content */

    [data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem;
    }

    /* Sidebar Heading */

    .sidebar-logo {
        text-align: center;
        padding: 15px 5px 22px 5px;
        margin-bottom: 15px;
        border-bottom: 1px solid #334155;
        animation: sidebarFade 0.8s ease;
    }

    .sidebar-logo h2 {
        background: linear-gradient(
            90deg,
            #A78BFA,
            #22D3EE
        );

        background-clip: text;
        -webkit-background-clip: text;
        color: transparent;

        font-size: 25px;
        font-weight: 900;
    }

    .sidebar-logo p {
        color: #94A3B8;
        font-size: 12px;
    }

    /* Navigation Buttons */

    [data-testid="stSidebar"] .stButton button {
        width: 100%;
        text-align: left;
        background: rgba(30, 41, 59, 0.65);
        color: #E2E8F0;
        border: 1px solid #334155;
        border-radius: 10px;
        padding: 10px 12px;
        margin-bottom: 5px;
        transition: all 0.3s ease;
    }

    [data-testid="stSidebar"] .stButton button:hover {
        background: linear-gradient(
            90deg,
            #6D28D9,
            #0891B2
        );

        color: white;
        border-color: #A78BFA;
        transform: translateX(5px);
        box-shadow: 0 0 15px rgba(139,92,246,0.35);
    }

    /* Sidebar Footer */

    .sidebar-footer {
        text-align: center;
        color: #64748B;
        font-size: 11px;
        padding: 18px 5px;
        border-top: 1px solid #334155;
        margin-top: 20px;
    }

    @keyframes sidebarFade {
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


def show_sidebar():
    """
    Display sidebar and return selected page name.
    """

    load_sidebar_css()

    pages = {
        "🏠 Dashboard": "Dashboard",
        "👨‍🎓 Students": "Students",
        "📚 Courses": "Courses",
        "📅 Attendance": "Attendance",
        "💰 Fees": "Fees",
        "📊 Results": "Results",
        "📈 Analytics": "Analytics",
    }

    with st.sidebar:

        st.markdown("""
        <div class="sidebar-logo">
            <h2>🎓 EduManage AI</h2>
            <p>Smart Student Management System</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("### MENU")

        if "selected_page" not in st.session_state:
            st.session_state.selected_page = "Dashboard"

        selected_page = st.session_state.selected_page

        for label, page_name in pages.items():

            if st.button(
                label,
                key=f"sidebar_{page_name}",
                use_container_width=True
            ):
                st.session_state.selected_page = page_name
                st.rerun()

        st.markdown("""
        <div class="sidebar-footer">
            <p>EduManage AI v1.0.0</p>
            <p>Powered by Python & Streamlit</p>
        </div>
        """, unsafe_allow_html=True)

    return st.session_state.selected_page

