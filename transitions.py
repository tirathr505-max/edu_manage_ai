
"""
EduManage AI - Page Transitions

Smooth transitions and animated navigation
for the Streamlit dashboard.
"""

import streamlit as st


def load_transition_css():
    """Load all page transition animations."""

    st.markdown("""
    <style>

    /* Page Fade In */

    .page-transition {
        animation: pageFade 0.8s ease-in-out;
    }

    @keyframes pageFade {
        from {
            opacity: 0;
            transform: translateY(25px);
        }

        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Slide From Left */

    .slide-left {
        animation: slideLeft 0.8s ease;
    }

    @keyframes slideLeft {
        from {
            opacity: 0;
            transform: translateX(-50px);
        }

        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    /* Slide From Right */

    .slide-right {
        animation: slideRight 0.8s ease;
    }

    @keyframes slideRight {
        from {
            opacity: 0;
            transform: translateX(50px);
        }

        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    /* Zoom Animation */

    .zoom-transition {
        animation: zoomIn 0.7s ease;
    }

    @keyframes zoomIn {
        from {
            opacity: 0;
            transform: scale(0.85);
        }

        to {
            opacity: 1;
            transform: scale(1);
        }
    }

    /* Animated Heading */

    .transition-heading {
        background: linear-gradient(
            90deg,
            #8B5CF6,
            #06B6D4,
            #A78BFA
        );

        background-size: 200% auto;

        color: transparent;
        background-clip: text;
        -webkit-background-clip: text;

        animation: headingGradient 4s linear infinite;

        font-size: 36px;
        font-weight: 900;
    }

    @keyframes headingGradient {
        to {
            background-position: 200% center;
        }
    }

    /* Section Transition */

    .section-transition {
        animation: sectionFade 1s ease;
    }

    @keyframes sectionFade {
        0% {
            opacity: 0;
            transform: translateY(15px);
        }

        100% {
            opacity: 1;
            transform: translateY(0);
        }
    }

    /* Welcome Animation */

    .welcome-animation {
        animation: welcome 1.2s ease;
    }

    @keyframes welcome {
        0% {
            opacity: 0;
            transform: scale(0.7);
        }

        70% {
            transform: scale(1.05);
        }

        100% {
            opacity: 1;
            transform: scale(1);
        }
    }

    </style>
    """, unsafe_allow_html=True)


def page_transition():
    """Apply smooth page transition."""

    load_transition_css()

    st.markdown(
        '<div class="page-transition"></div>',
        unsafe_allow_html=True
    )


def show_animated_header(title, subtitle=None):
    """Display animated page heading."""

    load_transition_css()

    st.markdown(
        f'<div class="transition-heading">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="section-transition">{subtitle}</div>',
            unsafe_allow_html=True
        )


def show_slide_section(content, direction="left"):
    """Display animated HTML section."""

    load_transition_css()

    animation_class = (
        "slide-left" if direction == "left"
        else "slide-right"
    )

    st.markdown(
        f'<div class="{animation_class}">{content}</div>',
        unsafe_allow_html=True
    )


def show_welcome_message():
    """Display dashboard welcome animation."""

    load_transition_css()

    st.markdown("""
    <div class="welcome-animation"
         style="
            padding: 22px;
            border-radius: 16px;
            background: linear-gradient(
                120deg,
                #312E81,
                #164E63
            );
            border: 1px solid #6366F1;
         ">

        <h2 style="color:white;">
            🎓 Welcome to EduManage AI
        </h2>

        <p style="color:#CFFAFE;">
            Smart Student Management and Academic Analytics
        </p>

    </div>
    """, unsafe_allow_html=True)


