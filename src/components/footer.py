
import streamlit as st


# =========================================
# HOME FOOTER
# =========================================

def footer_home():

    st.markdown(
        """
        <footer class="footer-home">

            <div class="footer-divider"></div>

            <div class="footer-home-content">

                <p class="footer-message">
                    Built with
                    <span class="footer-heart">♥</span>
                    for smarter attendance
                </p>

                <div class="footer-brand">
                    <span class="footer-brand-name">
                        Attend<span class="footer-ai">AI</span>
                    </span>

                    <span class="footer-dot">·</span>

                    <span class="footer-description">
                        Smart Attendance System
                    </span>
                </div>

            </div>

        </footer>
        """,
        unsafe_allow_html=True
    )


# =========================================
# DASHBOARD FOOTER
# =========================================

def footer_dashboard():

    st.markdown(
        """
        <footer class="footer-dashboard">

            <div class="footer-divider"></div>

            <div class="footer-dashboard-content">

                <p class="footer-powered">
                    Powered by
                    <span class="footer-brand-name">
                        AttendAI
                    </span>
                </p>

                <span class="footer-caption">
                    Verified Identity. Trusted Presence.
                </span>

            </div>

        </footer>
        """,
        unsafe_allow_html=True
    )
