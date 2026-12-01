import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase

import time


@st.dialog("Enroll in Subject", width="small")
def enroll_dialog():

    # ---------- Header ----------
    st.markdown(
        """
        <div style="
            text-align:center;
            padding:5px 0 20px 0;
        ">
            <div style="
                width:72px;
                height:72px;
                border-radius:22px;
                background:linear-gradient(135deg,#E0F2FE,#DBEAFE);
                display:flex;
                align-items:center;
                justify-content:center;
                margin:0 auto 15px auto;
                font-size:32px;
            ">
                🎓
            </div>

            <h3 style="margin-bottom:6px;">
                Join Your Classroom
            </h3>

            <p style="
                color:#888;
                font-size:14px;
                margin-bottom:0;
            ">
                Enter the enrollment code shared by your teacher.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Input ----------
    join_code = st.text_input(
        "Subject Code",
        placeholder="e.g. CS101",
        help="Enter the subject code provided by your teacher.",
    )

    st.markdown(
        """
        <div style="
            font-size:12px;
            color:#94A3B8;
            margin-top:-10px;
            margin-bottom:15px;
        ">
            Make sure the code is entered correctly.
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Enrollment ----------
    if st.button(
        "Join Subject",
        type="primary",
        use_container_width=True
    ):

        if not join_code.strip():
            st.warning("Please enter a subject code.")

        else:
            try:
                code = join_code.strip().upper()

                # Fetch subject
                res = (
                    supabase.table("subjects")
                    .select("subject_id, name, subject_code")
                    .eq("subject_code", code)
                    .execute()
                )

                # Subject doesn't exist
                if not res.data:
                    st.error(
                        "Subject not found. Please check your code and try again."
                    )

                else:
                    subject = res.data[0]
                    student_id = st.session_state.student_data["student_id"]

                    # Check existing enrollment
                    check = (
                        supabase.table("subject_students")
                        .select("*")
                        .eq("subject_id", subject["subject_id"])
                        .eq("student_id", student_id)
                        .execute()
                    )

                    # Already enrolled
                    if check.data:
                        st.markdown(
                            """
                            <div style="
                                text-align:center;
                                padding:15px 0;
                            ">
                                <div style="font-size:35px;">✓</div>
                                <h4>Already Enrolled</h4>
                                <p style="color:#888;">
                                    You are already enrolled in this subject.
                                </p>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    # Enroll student
                    else:
                        with st.spinner("Joining subject..."):
                            enroll_student_to_subject(
                                student_id,
                                subject["subject_id"]
                            )

                        st.success(
                            f"Successfully enrolled in {subject['name']}! 🎉"
                        )

                        st.toast("Enrollment successful!")

                        time.sleep(1)
                        st.rerun()

            except Exception as e:
                st.error(f"Enrollment failed: {str(e)}")

    # ---------- Footer ----------
    st.markdown(
        """
        <div style="
            text-align:center;
            color:#94A3B8;
            font-size:12px;
            padding-top:15px;
        ">
            AttendAI · Verified Identity · Trusted Presence
        </div>
        """,
        unsafe_allow_html=True
    )