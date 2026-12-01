import streamlit as st


def style_base_layout():

    st.markdown("""
    <style>

    /* ==========================================
       FONT IMPORTS
    ========================================== */

    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');


    /* ==========================================
       GLOBAL APP
    ========================================== */

    html, body, [class*="css"] {
        font-family: 'Outfit', sans-serif !important;
    }

    .stApp {
        background: #F8FAFC !important;
        color: #0F172A !important;
    }

    /* Main content */

    .main {
        background: #F8FAFC !important;
    }

    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2.5rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
        max-width: 1500px !important;
    }


    /* ==========================================
       HIDE STREAMLIT CHROME
    ========================================== */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent !important;
    }

    [data-testid="stToolbar"] {
        visibility: hidden;
    }


    /* ==========================================
       TYPOGRAPHY
    ========================================== */

    h1, h2, h3, h4, h5, h6 {
        font-family: 'Outfit', sans-serif !important;
        color: #0F172A !important;
        letter-spacing: -0.5px !important;
    }

    h1 {
        font-size: 2.6rem !important;
        font-weight: 800 !important;
        line-height: 1.15 !important;
        margin-bottom: 0.5rem !important;
    }

    h2 {
        font-size: 2rem !important;
        font-weight: 750 !important;
        line-height: 1.2 !important;
        margin-bottom: 0.6rem !important;
    }

    h3 {
        font-size: 1.5rem !important;
        font-weight: 700 !important;
        line-height: 1.3 !important;
    }

    h4 {
        font-size: 1.15rem !important;
        font-weight: 650 !important;
    }

    p, label, span, div {
        font-family: 'Outfit', sans-serif;
    }

    p {
        color: #475569;
        line-height: 1.65;
    }


    /* ==========================================
       BUTTONS
    ========================================== */

    .stButton > button,
    .stFormSubmitButton > button {

        background: linear-gradient(
            135deg,
            #2563EB,
            #4F46E5
        ) !important;

        color: #FFFFFF !important;

        border: none !important;
        border-radius: 12px !important;

        padding: 0.65rem 1.25rem !important;

        font-family: 'Outfit', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;

        min-height: 44px !important;

        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.15) !important;

        transition: all 0.2s ease !important;
    }

    .stButton > button:hover,
    .stFormSubmitButton > button:hover {

        transform: translateY(-2px) !important;

        box-shadow: 0 7px 18px rgba(37, 99, 235, 0.22) !important;

        border: none !important;
    }

    .stButton > button:active {
        transform: scale(0.98) !important;
    }


    /* Secondary buttons */

    .stButton > button[kind="secondary"] {

        background: #FFFFFF !important;

        color: #334155 !important;

        border: 1px solid #E2E8F0 !important;

        box-shadow: none !important;
    }

    .stButton > button[kind="secondary"]:hover {

        background: #F8FAFC !important;

        border-color: #CBD5E1 !important;
    }


    /* Tertiary buttons */

    .stButton > button[kind="tertiary"] {

        background: #0F172A !important;

        color: #FFFFFF !important;

        box-shadow: none !important;
    }


    /* Disabled buttons */

    .stButton > button:disabled {

        background: #E2E8F0 !important;

        color: #94A3B8 !important;

        box-shadow: none !important;

        transform: none !important;
    }


    /* ==========================================
       INPUTS
    ========================================== */

    .stTextInput input,
    .stTextArea textarea,
    .stNumberInput input {

        background: #FFFFFF !important;

        border: 1px solid #E2E8F0 !important;

        border-radius: 12px !important;

        color: #0F172A !important;

        font-family: 'Outfit', sans-serif !important;

        padding: 0.7rem 0.85rem !important;

        transition: all 0.2s ease !important;
    }

    .stTextInput input:focus,
    .stTextArea textarea:focus,
    .stNumberInput input:focus {

        border-color: #3B82F6 !important;

        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.12) !important;
    }

    .stTextInput input::placeholder,
    .stTextArea textarea::placeholder {

        color: #94A3B8 !important;
    }


    /* ==========================================
       SELECTBOX
    ========================================== */

    .stSelectbox div[data-baseweb="select"] > div {

        background: #FFFFFF !important;

        border-radius: 12px !important;

        border-color: #E2E8F0 !important;
    }


    /* ==========================================
       CHECKBOX & RADIO
    ========================================== */

    .stCheckbox label,
    .stRadio label {

        color: #334155 !important;

        font-family: 'Outfit', sans-serif !important;
    }


    /* ==========================================
       DATAFRAMES
    ========================================== */

    [data-testid="stDataFrame"] {

        border: 1px solid #E2E8F0 !important;

        border-radius: 14px !important;

        overflow: hidden !important;
    }


    /* ==========================================
       ALERTS
    ========================================== */

    [data-testid="stAlert"] {

        border-radius: 12px !important;

        border: none !important;

        font-family: 'Outfit', sans-serif !important;
    }


    /* ==========================================
       METRICS
    ========================================== */

    [data-testid="stMetric"] {

        background: #FFFFFF;

        padding: 18px;

        border: 1px solid #E2E8F0;

        border-radius: 16px;
    }

    [data-testid="stMetricLabel"] {

        color: #64748B !important;

        font-weight: 500 !important;
    }

    [data-testid="stMetricValue"] {

        color: #0F172A !important;

        font-weight: 750 !important;
    }


    /* ==========================================
       CARDS / CONTAINERS
    ========================================== */

    [data-testid="stVerticalBlockBorderWrapper"] {

        border-radius: 16px !important;

        border-color: #E2E8F0 !important;
    }


    /* ==========================================
       DIVIDERS
    ========================================== */

    hr {

        border-color: #E2E8F0 !important;

        margin-top: 1.5rem !important;

        margin-bottom: 1.5rem !important;
    }


    /* ==========================================
       PROGRESS BAR
    ========================================== */

    .stProgress > div > div > div > div {

        background: linear-gradient(
            90deg,
            #3B82F6,
            #6366F1
        ) !important;

        border-radius: 20px !important;
    }


    /* ==========================================
       FILE UPLOADER
    ========================================== */

    [data-testid="stFileUploader"] {

        background: #FFFFFF !important;

        border: 1px dashed #CBD5E1 !important;

        border-radius: 14px !important;

        padding: 12px !important;
    }


    /* ==========================================
       AUDIO INPUT
    ========================================== */

    [data-testid="stAudioInput"] {

        background: #FFFFFF !important;

        border: 1px solid #E2E8F0 !important;

        border-radius: 14px !important;

        padding: 12px !important;
    }


    /* ==========================================
       DIALOGS
    ========================================== */

    [data-testid="stDialog"] > div {

        border-radius: 20px !important;
    }

    [data-testid="stDialog"] {

        font-family: 'Outfit', sans-serif !important;
    }


    /* ==========================================
       SIDEBAR
    ========================================== */

    [data-testid="stSidebar"] {

        background: #FFFFFF !important;

        border-right: 1px solid #E2E8F0 !important;
    }

    [data-testid="stSidebar"] > div:first-child {

        padding-top: 1.5rem !important;
    }


    /* ==========================================
       RESPONSIVE
    ========================================== */

    @media (max-width: 768px) {

        .block-container {

            padding-left: 1rem !important;

            padding-right: 1rem !important;

            padding-top: 1rem !important;
        }

        h1 {
            font-size: 2rem !important;
        }

        h2 {
            font-size: 1.6rem !important;
        }

        h3 {
            font-size: 1.25rem !important;
        }
    }

    </style>
    """, unsafe_allow_html=True)