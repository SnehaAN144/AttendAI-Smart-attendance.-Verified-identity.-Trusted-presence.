
import streamlit as st

from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

from src.components.dialog_auto_enroll import auto_enroll_dialog


def main():

    # =========================================
    # PAGE CONFIGURATION
    # =========================================

    st.set_page_config(
        page_title="AttendAI | Smart Attendance System",
        page_icon="https://i.ibb.co/YTYGn5qV/logo.png",
        layout="wide",
        initial_sidebar_state="collapsed"
    )

    # =========================================
    # SESSION INITIALIZATION
    # =========================================

    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None

    if "is_logged_in" not in st.session_state:
        st.session_state["is_logged_in"] = False

    # =========================================
    # APPLICATION ROUTING
    # =========================================

    match st.session_state["login_type"]:

        case "teacher":
            teacher_screen()

        case "student":
            student_screen()

        case _:
            home_screen()

    # =========================================
    # AUTOMATIC CLASS ENROLLMENT
    # =========================================

    join_code = st.query_params.get("join-code")

    if join_code:

        # Redirect unauthenticated users to student login
        if st.session_state["login_type"] != "student":

            st.session_state["login_type"] = "student"
            st.rerun()

        # Open enrollment dialog after student login
        if (
            st.session_state.get("is_logged_in")
            and st.session_state.get("user_role") == "student"
        ):

            auto_enroll_dialog(join_code)


if __name__ == "__main__":
    main()
