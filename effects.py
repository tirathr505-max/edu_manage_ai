
"""
EduManage AI - Advanced Animation Effects

Creates glowing, floating, fading and pulse effects
for the Streamlit student management dashboard.
"""

import streamlit as st


def add_glow_effect(
    color="#8B5CF6",
    intensity="medium"
):
    """Apply a glowing neon effect."""

    shadows = {
        "low": "0 0 8px",
        "medium": "0 0 18px",
        "high": "0 0 30px"
    }

    shadow = shadows.get(intensity, shadows["medium"])

    st.markdown(f"""
    <style>
    .glow-effect {{
        border: 1px solid {color};
        box-shadow: {shadow} {color};
        border-radius: 16px;
        padding: 20px;
        transition: all 0.4s ease;
    }}

    .glow-effect:hover {{
        box-shadow: 0 0 35px {color};
        transform: translateY(-5px);
    }}
    </style>
    """, unsafe_allow_html=True)


def add_fade_animation():
    """Apply fade-in animation to dashboard content."""

    st.markdown("""
    <style>

    .fade-animation {
        animation: fadeEffect 1s ease-in-out;
    }

    @keyframes fadeEffect {
        from {
            opacity: 0;
            transform: translateY(25px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    </style>
    """, unsafe_allow_html=True)


def add_floating_animation():
    """Create a floating animation."""

    st.markdown("""
    <style>

    .floating-effect {
        animation: floating 3s ease-in-out infinite;
    }

    @keyframes floating {
        0%, 100% {
            transform: translateY(0);
        }

        50% {
            transform: translateY(-10px);
        }
    }

    </style>
    """, unsafe_allow_html=True)


def add_pulse_animation():
    """Create a continuous pulse effect."""

    st.markdown("""
    <style>

    .pulse-effect {
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0% {
            transform: scale(1);
            opacity: 1;
        }

        50% {
            transform: scale(1.04);
            opacity: 0.8;
        }

        100% {
            transform: scale(1);
            opacity: 1;
        }
    }

    </style>
    """, unsafe_allow_html=True)


def add_gradient_animation():
    """Create an animated gradient background."""

    st.markdown("""
    <style>

    .gradient-effect {
        background: linear-gradient(
            120deg,
            #7C3AED,
            #06B6D4,
            #2563EB,
            #7C3AED
        );

        background-size: 300% 300%;

        animation: gradientAnimation 6s ease infinite;

        border-radius: 15px;
        padding: 20px;
        color: white;
    }

    @keyframes gradientAnimation {
        0% {
            background-position: 0% 50%;
        }

        50% {
            background-position: 100% 50%;
        }

        100% {
            background-position: 0% 50%;
        }
    }

    </style>
    """, unsafe_allow_html=True)


def add_neon_border(color="#06B6D4"):
    """Create neon border animation."""

    st.markdown(f"""
    <style>

    .neon-border {{
        border: 2px solid {color};
        border-radius: 15px;
        padding: 20px;

        animation: neonGlow 2s ease-in-out infinite alternate;
    }}

    @keyframes neonGlow {{
        from {{
            box-shadow: 0 0 5px {color};
        }}

        to {{
            box-shadow: 0 0 25px {color};
        }}
    }}

    </style>
    """, unsafe_allow_html=True)


def show_success_animation(message="Operation Successful!"):
    """Display an animated success message."""

    st.markdown(f"""
    <div style="
        background: linear-gradient(90deg,#064E3B,#065F46);
        border: 1px solid #10B981;
        border-radius: 12px;
        padding: 15px;
        color: white;
        animation: fadeEffect 0.8s ease;
    ">
        <b>✓ {message}</b>
    </div>
    """, unsafe_allow_html=True)


def show_warning_animation(message="Please check your information!"):
    """Display an animated warning message."""

    st.markdown(f"""
    <div style="
        background: #78350F;
        border: 1px solid #F59E0B;
        border-radius: 12px;
        padding: 15px;
        color: white;
        animation: pulse 2s infinite;
    ">
        <b>⚠ {message}</b>
    </div>
    """, unsafe_allow_html=True)


