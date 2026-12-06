
"""
EduManage AI - Loading Animations

Provides animated loading indicators
for the Streamlit application.
"""

import streamlit as st


def show_loading_animation(message="Loading..."):
    """
    Display a professional animated loading spinner.

    Parameters:
        message (str): Text displayed during loading.
    """

    st.markdown("""
    <style>
    .loading-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 15px;
        padding: 22px;
        margin: 15px 0;
        background: linear-gradient(
            120deg,
            rgba(49, 46, 129, 0.35),
            rgba(8, 145, 178, 0.20)
        );
        border: 1px solid rgba(139, 92, 246, 0.5);
        border-radius: 16px;
        animation: loadingFade 0.8s ease;
    }

    .loading-spinner {
        width: 32px;
        height: 32px;
        border: 4px solid rgba(255,255,255,0.15);
        border-top: 4px solid #8B5CF6;
        border-right: 4px solid #06B6D4;
        border-radius: 50%;
        animation: loadingSpin 0.9s linear infinite;
    }

    .loading-text {
        color: #E2E8F0;
        font-size: 16px;
        font-weight: 600;
    }

    @keyframes loadingSpin {
        100% {
            transform: rotate(360deg);
        }
    }

    @keyframes loadingFade {
        from {
            opacity: 0;
            transform: translateY(12px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    </style>
    """, unsafe_allow_html=True)

    safe_message = (
        str(message)
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
        .replace("'", "&#x27;")
    )

    st.markdown(
        f"""
        <div class="loading-container">
            <div class="loading-spinner"></div>
            <div class="loading-text">{safe_message}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def run_with_spinner(message="Please wait..."):
    """
    Return Streamlit's native spinner context manager.

    Example:
        with run_with_spinner("Loading students..."):
            load_students()
    """
    return st.spinner(message)


def show_progress_bar(progress=0):
    """
    Display a progress bar.

    Parameters:
        progress (int): Progress value from 0 to 100.
    """

    progress = max(0, min(100, int(progress)))

    st.progress(
        progress,
        text=f"Loading... {progress}%"
    )


