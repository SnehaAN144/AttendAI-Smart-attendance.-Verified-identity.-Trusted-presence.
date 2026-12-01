import streamlit as st
from src.database.db import create_subject


@st.dialog("Create New Subject", width="small")
def create_subject_dialog(teacher_id):

    # ---------- Header ----------
    st.markdown(
        """
        <div style="text-align:center;padding:5px 0 18px 0;">
            <div style="
                width:68px;
                height:68px;
                border-radius:20px;
                background:linear-gradient(135deg,#E0F2FE,#DBEAFE);
                display:flex;
                align-items:center;
                justify-content:center;
                margin:0 auto 14px auto;
                font-size:30px;
            ">
                📚
            </div>

            <h3 style="margin-bottom:5px;">
                Add a New Subject
            </h3>

            <p style="color:#888;font-size:14px;">
                Create a subject and start managing attendance.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Form ----------
    with st.form("create_subject_form"):

        st.markdown("##### Subject Information")

        sub_id = st.text_input(
            "Subject Code",
            placeholder="e.g. CS101",
            help="Enter a unique subject code."
        )

        sub_name = st.text_input(
            "Subject Name",
            placeholder="e.g. Introduction to Computer Science"
        )

        sub_section = st.text_input(
            "Section",
            placeholder="e.g. A"
        )

        st.markdown(
            """
            <div style="
                font-size:12px;
                color:#94A3B8;
                padding:5px 0 12px 0;
            ">
                All fields are required to create a subject.
            </div>
            """,
            unsafe_allow_html=True
        )

        submitted = st.form_submit_button(
            "Create Subject",
            type="primary",
            use_container_width=True
        )

        if submitted:

            # ---------- Validation ----------
            if not sub_id.strip() or not sub_name.strip() or not sub_section.strip():
                st.warning("Please fill in all the fields.")

            else:
                try:

                    create_subject(
                        sub_id.strip(),
                        sub_name.strip(),
                        sub_section.strip(),
                        teacher_id
                    )

                    st.success("🎉 Subject created successfully!")
                    st.toast("Subject created successfully!")

                    st.rerun()

                except Exception as e:
                    st.error(f"Unable to create subject: {str(e)}")

    # ---------- Footer ----------
    st.markdown(
        """
        <div style="
            text-align:center;
            font-size:12px;
            color:#94A3B8;
            padding-top:8px;
        ">
            AttendAI · Smart Attendance Management
        </div>
        """,
        unsafe_allow_html=True
    )