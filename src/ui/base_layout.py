
import streamlit as st


# =========================================
# HOME PAGE BACKGROUND
# =========================================

def style_background_home():

    st.markdown("""
        <style>

            /* Main home background */
            .stApp {
                background: #5865F2 !important;
            }

            /* Home page cards */
            div[data-testid="column"] {
                background-color: #E0E3FF;
                padding: 2.5rem !important;
                border-radius: 3.5rem !important;
            }

        </style>
    """, unsafe_allow_html=True)


# =========================================
# DASHBOARD BACKGROUND
# =========================================

def style_background_dashboard():

    st.markdown("""
        <style>

            .stApp {
                background: #E0E3FF !important;
            }

        </style>
    """, unsafe_allow_html=True)


# =========================================
# GLOBAL BASE STYLING
# =========================================

def style_base_layout():

    st.markdown("""
        <style>

            /* Google Fonts */
            @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&family=Outfit:wght@100..900&display=swap');


            /* Hide Streamlit default elements */
            #MainMenu,
            footer,
            header {
                visibility: hidden;
            }


            /* Main content spacing */
            .block-container {
                padding-top: 1.5rem !important;
                padding-bottom: 2rem !important;
            }


            /* Main headings */
            h1 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 3.5rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0 !important;
                font-weight: 900 !important;
            }


            h2 {
                font-family: 'Climate Crisis', sans-serif !important;
                font-size: 2rem !important;
                line-height: 1.1 !important;
                margin-bottom: 0 !important;
            }


            /* Body typography */
            h3,
            h4,
            h5,
            p,
            label,
            span {
                font-family: 'Outfit', sans-serif;
            }


            /* General buttons */
            .stButton button {
                border-radius: 1.5rem !important;
                background-color: #5865F2 !important;
                color: #FFFFFF !important;
                padding: 10px 20px !important;
                border: none !important;
                transition: all 0.25s ease-in-out !important;
                font-family: 'Outfit', sans-serif !important;
            }


            /* Secondary buttons */
            .stButton button[kind="secondary"] {
                background-color: #EB459E !important;
                color: #FFFFFF !important;
            }


            /* Tertiary buttons */
            .stButton button[kind="tertiary"] {
                background-color: #171717 !important;
                color: #FFFFFF !important;
            }


            /* Button hover effect */
            .stButton button:hover {
                transform: scale(1.05);
                filter: brightness(1.05);
            }

        </style>
    """, unsafe_allow_html=True)
