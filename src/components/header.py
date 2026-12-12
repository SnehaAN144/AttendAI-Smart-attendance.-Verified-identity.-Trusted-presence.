import streamlit as st


def header_home():
    st.markdown("""
        <div class="hero">
            <h1><span class="brand-mark" aria-hidden="true"></span>AttendAI</h1>
            <p>Smart attendance. Verified identity. Trusted presence.</p>
        </div>
    """, unsafe_allow_html=True)


def header_dashboard():
    st.markdown("""
        <div class="brand"><span class="brand-mark" aria-hidden="true"></span>AttendAI</div>
    """, unsafe_allow_html=True)
