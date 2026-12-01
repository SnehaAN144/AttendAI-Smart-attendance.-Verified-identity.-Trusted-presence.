import streamlit as st


LOGO_URL = "assets/logo.webp"

def header_home():
    st.markdown(
        f"""
        <div class="home-brand">
            <div class="brand-logo-wrapper">
                <img src="{LOGO_URL}" class="brand-logo-home"/>
            </div>

            <h1 class="brand-title">
                Attend<span>AI</span>
            </h1>

            <p class="brand-tagline">
                Smart Attendance. Verified Identity. Trusted Presence.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


def header_dashboard():
    st.markdown(
        f"""
        <div class="dashboard-brand">
            <img src="{LOGO_URL}" class="brand-logo-dashboard"/>

            <div class="brand-text">
                <div class="brand-name">
                    Attend<span>AI</span>
                </div>

                <div class="brand-subtitle">
                    SMART ATTENDANCE SYSTEM
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )