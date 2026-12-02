
import streamlit as st
from pathlib import Path


# =========================================
# PAGE CONFIGURATION
# =========================================

LOGO_PATH = (
    Path(__file__).resolve().parent
    / "src"
    / "assets"
    / "logo.webp"
)

st.set_page_config(
    page_title="AttendAI | Smart Attendance System",
    page_icon=str(LOGO_PATH) if LOGO_PATH.is_file() else "🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# =========================================
# APPLICATION IMPORTS
# =========================================

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

from src.components.dialog_auto_enroll import auto_enroll_dialog


# =========================================
# MAIN APPLICATION
# =========================================

def main():

    # =====================================
    # SESSION INITIALIZATION
    # =====================================

    st.session_state.setdefault("login_type", None)
    st.session_state.setdefault("is_logged_in", False)

    # =====================================
    # JOIN CODE HANDLING
    # =====================================

    join_code = st.query_params.get("join-code")

    if join_code and st.session_state["login_type"] != "student":

        st.session_state["login_type"] = "student"
        st.rerun()

    # =====================================
    # APPLICATION ROUTING
    # =====================================

    login_type = st.session_state.get("login_type")

    if login_type == "teacher":

        teacher_screen()

    elif login_type == "student":

        student_screen()

    else:

        home_screen()

    # =====================================
    # AUTOMATIC CLASS ENROLLMENT
    # =====================================

    if (
        join_code
        and st.session_state.get("login_type") == "student"
        and st.session_state.get("is_logged_in")
        and st.session_state.get("user_role") == "student"
    ):

        auto_enroll_dialog(join_code)


# =========================================
# APPLICATION ENTRY POINT
# =========================================

if __name__ == "__main__":
    main()
