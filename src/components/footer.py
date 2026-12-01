import streamlit as st


def footer_home():
    st.markdown("""
        <div class="footer-home">
            <div class="footer-divider"></div>

            <p>
                Built with <span class="footer-heart">♥</span>
                for smarter attendance
            </p>

            <div class="footer-brand">
                Attend<span>AI</span>
                <span class="footer-dot">·</span>
                Smart Attendance System
            </div>
        </div>
    """, unsafe_allow_html=True)


def footer_dashboard():
    st.markdown("""
        <div class="footer-dashboard">
            <div class="footer-divider"></div>

            <p>
                Powered by <span class="footer-brand-name">AttendAI</span>
            </p>

            <span class="footer-caption">
                Verified Identity. Trusted Presence.
            </span>
        </div>
    """, unsafe_allow_html=True)