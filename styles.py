
import streamlit as st


def load_global_css():
    """Apply EduManage AI premium 3D theme globally."""

    st.markdown("""
    <style>

    /* ===== GLOBAL BACKGROUND ===== */

    .stApp {
        background:
            radial-gradient(ellipse at 10% 10%, rgba(109,40,217,.19), transparent 35%),
            radial-gradient(ellipse at 90% 80%, rgba(8,145,178,.15), transparent 35%),
            linear-gradient(135deg, #080D1C, #10172A 55%, #15102D);

        color: #F8FAFC;
    }

    [data-testid="stMainBlockContainer"] {
        padding-top: 2rem;
        animation: pageEnter .65s ease both;
    }

    /* ===== HEADINGS ===== */

    h1, h2, h3 {
        color: #F8FAFC !important;
        font-weight: 800 !important;
        letter-spacing: -.5px;
    }

    h1 {
        background: linear-gradient(90deg, #C4B5FD, #67E8F9);
        background-clip: text;
        -webkit-background-clip: text;
        color: transparent !important;
    }

    p, label, [data-testid="stMarkdownContainer"] {
        color: #CBD5E1;
    }

    /* ===== SIDEBAR ===== */

    [data-testid="stSidebar"] {
        background:
            radial-gradient(circle at top left, rgba(124,58,237,.25), transparent 40%),
            linear-gradient(160deg, #080D1C, #111827, #171338) !important;

        border-right: 1px solid rgba(167,139,250,.3);
        box-shadow: 12px 0 40px rgba(0,0,0,.35);
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #E2E8F0;
    }

    /* ===== 3D METRIC CARDS ===== */

    [data-testid="stMetric"] {
        background: linear-gradient(145deg,
            rgba(30,41,59,.92),
            rgba(17,24,39,.88));

        border: 1px solid rgba(167,139,250,.24);
        border-radius: 19px;
        padding: 20px 18px;

        box-shadow:
            0 12px 25px rgba(0,0,0,.28),
            inset 0 1px 0 rgba(255,255,255,.08);

        transform: perspective(900px) translateZ(0);
        transition: transform .35s ease, box-shadow .35s ease,
                    border-color .35s ease;

        animation: cardEntrance .7s ease both;
    }

    [data-testid="stMetric"]:hover {
        transform: perspective(900px) translateY(-8px) rotateX(3deg) rotateY(-2deg) translateZ(12px);

        border-color: rgba(34,211,238,.7);

        box-shadow:
            0 22px 40px rgba(0,0,0,.38),
            0 0 22px rgba(124,58,237,.22);
    }

    [data-testid="stMetricLabel"] {
        color: #94A3B8 !important;
        font-weight: 700;
    }

    [data-testid="stMetricValue"] {
        color: #67E8F9 !important;
        font-weight: 900;
    }

    [data-testid="stMetricDelta"] {
        color: #34D399 !important;
    }

    /* ===== CONTAINERS / PANELS ===== */

    [data-testid="stVerticalBlockBorderWrapper"] {
        background: rgba(20,29,48,.55);
        border: 1px solid rgba(148,163,184,.16);
        border-radius: 18px;

        box-shadow:
            0 12px 28px rgba(0,0,0,.20),
            inset 0 1px 0 rgba(255,255,255,.04);

        transition: transform .3s ease, border-color .3s ease;
    }

    [data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(139,92,246,.4);
        transform: translateY(-3px);
    }

    /* ===== BUTTONS ===== */

    .stButton > button,
    .stDownloadButton > button {
        border: 1px solid rgba(167,139,250,.4);
        border-radius: 12px;

        color: white;
        font-weight: 700;

        background: linear-gradient(110deg, #6D28D9, #0891B2);

        box-shadow: 0 7px 18px rgba(109,40,217,.22);

        transition: all .3s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        transform: translateY(-4px) scale(1.02);
        box-shadow: 0 12px 28px rgba(34,211,238,.25);
        border-color: #67E8F9;
        color: white;
    }

    /* ===== INPUTS ===== */

    input, textarea {
        background: rgba(15,23,42,.8) !important;
        color: white !important;
        border-radius: 10px !important;
    }

    [data-baseweb="select"] > div {
        background: rgba(15,23,42,.85);
        border-color: rgba(167,139,250,.3);
        border-radius: 10px;
    }

    /* ===== DATAFRAMES / TABLES ===== */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        border: 1px solid rgba(167,139,250,.22);
        border-radius: 14px;
        overflow: hidden;
        box-shadow: 0 10px 25px rgba(0,0,0,.2);
    }

    /* ===== CHART PANELS ===== */

    [data-testid="stPlotlyChart"],
    [data-testid="stArrowVegaLiteChart"] {
        background: rgba(15,23,42,.55);
        border: 1px solid rgba(148,163,184,.16);
        border-radius: 17px;
        padding: 8px;
        box-shadow: 0 10px 25px rgba(0,0,0,.18);
    }

    /* ===== TABS ===== */

    [data-testid="stTabs"] button {
        color: #94A3B8;
        font-weight: 700;
    }

    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #67E8F9;
        border-bottom-color: #A78BFA;
    }

    /* ===== SCROLLBAR ===== */

    ::-webkit-scrollbar {
        width: 7px;
        height: 7px;
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(#7C3AED, #0891B2);
        border-radius: 10px;
    }

    /* ===== ANIMATIONS ===== */

    @keyframes pageEnter {
        from {
            opacity: 0;
            transform: translateY(14px) scale(.99);
        }
        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    @keyframes cardEntrance {
        from {
            opacity: 0;
            transform: translateY(22px) scale(.96);
        }
        to {
            opacity: 1;
            transform: translateY(0) scale(1);
        }
    }

    /* ===== REDUCED MOTION ACCESSIBILITY ===== */

    @media (prefers-reduced-motion: reduce) {
        *, *::before, *::after {
            animation-duration: .01ms !important;
            transition-duration: .01ms !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)


