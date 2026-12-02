import streamlit as st

from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def home_screen():

    # Apply styles first
    style_base_layout()
    style_background_home()

    # =========================================
    # HERO SECTION
    # =========================================

    st.markdown("""
        <style>

        /* Home page background */
        .stApp {
            background:
                radial-gradient(
                    circle at 15% 15%,
                    rgba(191, 219, 254, 0.65),
                    transparent 30%
                ),
                radial-gradient(
                    circle at 85% 20%,
                    rgba(221, 214, 254, 0.55),
                    transparent 30%
                ),
                #F8FAFC !important;
        }

        /* Main content spacing */
        .block-container {
            max-width: 1200px !important;
            padding-top: 1.5rem !important;
            padding-bottom: 2rem !important;
        }

        /* Hero section */
        .home-hero {
            text-align: center;
            padding: 25px 20px 35px 20px;
        }

        .home-eyebrow {
            display: inline-block;
            padding: 7px 15px;
            background: rgba(219, 234, 254, 0.75);
            border: 1px solid #BFDBFE;
            border-radius: 50px;
            color: #2563EB;
            font-size: 12px;
            font-weight: 700;
            letter-spacing: 1px;
            margin-bottom: 18px;
        }

        .home-heading {
            font-family: 'Outfit', sans-serif;
            font-size: 42px;
            font-weight: 800;
            color: #0F172A;
            letter-spacing: -1.5px;
            line-height: 1.15;
            margin-bottom: 12px;
        }

        .home-heading span {
            background: linear-gradient(
                135deg,
                #2563EB,
                #6366F1
            );
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .home-description {
            max-width: 600px;
            margin: 0 auto;
            color: #64748B;
            font-size: 16px;
            line-height: 1.7;
        }

        /* Portal cards */
        div[data-testid="column"] {
            background: transparent !important;
        }

        div[data-testid="column"] > div > div > div[data-testid="stVerticalBlock"] {
            background: rgba(255,255,255,0.88);
            border: 1px solid #E2E8F0;
            border-radius: 24px;
            padding: 30px 25px;
            box-shadow: 0 8px 30px rgba(15,23,42,0.04);
            transition: all 0.25s ease;
        }

        div[data-testid="column"] > div > div > div[data-testid="stVerticalBlock"]:hover {
            border-color: #BFDBFE;
            box-shadow: 0 15px 35px rgba(37,99,235,0.09);
            transform: translateY(-4px);
        }

        /* Portal heading */
        .portal-title {
            font-size: 23px;
            font-weight: 750;
            color: #0F172A;
            margin-bottom: 5px;
        }

        .portal-subtitle {
            font-size: 13px;
            color: #64748B;
            line-height: 1.6;
            margin-bottom: 15px;
        }

        .portal-badge {
            display: inline-block;
            background: #EFF6FF;
            color: #2563EB;
            padding: 6px 11px;
            border-radius: 30px;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.5px;
            margin-bottom: 15px;
        }

        /* Images */
        div[data-testid="stImage"] {
            display: flex;
            justify-content: center;
            margin: 10px 0 18px 0;
        }

        div[data-testid="stImage"] img {
            object-fit: contain;
            transition: transform 0.3s ease;
        }

        div[data-testid="stImage"] img:hover {
            transform: scale(1.05);
        }

        /* Buttons */
        .stButton > button {
            border-radius: 13px !important;
            min-height: 48px !important;
            font-weight: 650 !important;
        }

        /* Footer spacing */
        .home-footer-space {
            height: 20px;
        }

        /* Responsive */
        @media (max-width: 768px) {

            .home-heading {
                font-size: 32px;
            }

            .home-description {
                font-size: 14px;
            }

            .home-hero {
                padding: 15px 10px 25px 10px;
            }

        }

        </style>
    """, unsafe_allow_html=True)


    # =========================================
    # BRAND HEADER
    # =========================================

    header_home()


    # =========================================
    # HERO TEXT
    # =========================================

    st.markdown("""
        <div class="home-hero">

            <div class="home-eyebrow">
                AI-POWERED SMART ATTENDANCE
            </div>

            <div class="home-heading">
                Attendance made <span>intelligent.</span>
            </div>

            <p class="home-description">
                A smarter way to manage classroom attendance through
                AI-powered identity verification and voice recognition.
                Secure, seamless, and reliable.
            </p>

        </div>
    """, unsafe_allow_html=True)


    # =========================================
    # PORTAL CARDS
    # =========================================

    col1, col2 = st.columns(2, gap="large")

    # =========================================
    # STUDENT PORTAL
    # =========================================

    with col1:

        with st.container():

            st.markdown("""
                <div class="portal-badge">
                    STUDENT ACCESS
                </div>

                <div class="portal-title">
                    Student Portal
                </div>

                <div class="portal-subtitle">
                    Access your classes, enroll in subjects,
                    and view your attendance records.
                </div>
            """, unsafe_allow_html=True)

            st.image(
                "https://i.ibb.co/844D9Lrt/mascot-student.png",
                width=180
            )

            if st.button(
                "Continue as Student",
                type="primary",
                icon=":material/arrow_outward:",
                icon_position="right",
                use_container_width=True
            ):

                st.session_state["login_type"] = "student"
                st.rerun()


    # =========================================
    # TEACHER PORTAL
    # =========================================

    with col2:

        with st.container():

            st.markdown("""
                <div class="portal-badge">
                    FACULTY ACCESS
                </div>

                <div class="portal-title">
                    Teacher Portal
                </div>

                <div class="portal-subtitle">
                    Manage classrooms, enroll students,
                    and record attendance with AI.
                </div>
            """, unsafe_allow_html=True)

            st.image(
                "https://i.ibb.co/CsmQQV6X/mascot-prof.png",
                width=180
            )

            if st.button(
                "Continue as Teacher",
                type="primary",
                icon=":material/arrow_outward:",
                icon_position="right",
                use_container_width=True
            ):

                st.session_state["login_type"] = "teacher"
                st.rerun()


    # =========================================
    # TRUST SECTION
    # =========================================

    st.markdown("""
        <div style="
            text-align:center;
            margin-top:35px;
            padding:15px;
        ">

            <div style="
                color:#64748B;
                font-size:13px;
                font-weight:500;
            ">
                🔒 Verified Identity
                &nbsp;&nbsp;·&nbsp;&nbsp;
                🤖 AI-Powered Recognition
                &nbsp;&nbsp;·&nbsp;&nbsp;
                📊 Smart Attendance
            </div>

        </div>
    """, unsafe_allow_html=True)


    # =========================================
    # FOOTER
    # =========================================

    footer_home()