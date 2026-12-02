
import streamlit as st
import base64
from pathlib import Path
from textwrap import dedent


# =========================================
# LOGO CONFIGURATION
# =========================================

LOGO_PATH = (
    Path(__file__).resolve().parents[1]
    / "assets"
    / "logo.webp"
)


def get_logo():

    if not LOGO_PATH.is_file():
        return None

    try:
        with open(LOGO_PATH, "rb") as logo_file:
            encoded_logo = base64.b64encode(
                logo_file.read()
            ).decode("utf-8")

        return f"data:image/webp;base64,{encoded_logo}"

    except (OSError, ValueError):
        return None


# =========================================
# HTML RENDERING HELPER
# =========================================

def render_html(content):

    clean_html = dedent(content).strip()

    st.markdown(
        clean_html,
        unsafe_allow_html=True
    )


# =========================================
# HOME HEADER
# =========================================

def header_home():

    logo_url = get_logo()

    if logo_url:
        logo_html = f"""
            <img
                src="{logo_url}"
                class="brand-logo-home"
                alt="AttendAI logo"
            />
        """
    else:
        logo_html = """
            <div class="brand-logo-fallback">A</div>
        """

    render_html(f"""
        <div class="home-brand">

            <div class="brand-logo-wrapper">
                {logo_html}
            </div>

            <div class="brand-content">

                <h1 class="brand-title">
                    Attend<span>AI</span>
                </h1>

                <p class="brand-tagline">
                    Smart Attendance. Verified Identity. Trusted Presence.
                </p>

            </div>

        </div>
    """)


# =========================================
# DASHBOARD HEADER
# =========================================

def header_dashboard():

    logo_url = get_logo()

    if logo_url:
        logo_html = f"""
            <img
                src="{logo_url}"
                class="brand-logo-dashboard"
                alt="AttendAI logo"
            />
        """
    else:
        logo_html = """
            <div class="brand-logo-fallback">A</div>
        """

    render_html(f"""
        <div class="dashboard-brand">

            <div class="dashboard-logo-wrapper">
                {logo_html}
            </div>

            <div class="brand-text">

                <div class="brand-name">
                    Attend<span>AI</span>
                </div>

                <div class="brand-subtitle">
                    SMART ATTENDANCE SYSTEM
                </div>

            </div>

        </div>
    """)
