import streamlit as st
from src.database.db import enroll_student_to_subject
from src.database.config import supabase

import time


@st.dialog("Quick Enrollment", width="small")
def auto_enroll_dialog(subject_code):

    student_id = st.session_state.student_data["student_id"]

    # ---------- Fetch subject ----------
    res = (
        supabase.table("subjects")
        .select("subject_id, name, subject_code")
        .eq("subject_code", subject_code)
        .execute()
    )

    # ---------- Subject not found ----------
    if not res.data:
        st.markdown(
            """
            <div style="
                text-align:center;
                padding:15px 10px;
            ">
                <div style="font-size:45px;">🔍</div>
                <h3 style="margin-bottom:5px;">Subject Not Found</h3>
                <p style="color:#888;">
                    We couldn't find a subject matching this code.
                    Please verify the subject code and try again.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("Close", use_container_width=True):
            st.query_params.clear()
            st.rerun()

        return

    subject = res.data[0]

    # ---------- Check existing enrollment ----------
    check = (
        supabase.table("subject_students")
        .select("*")
        .eq("subject_id", subject["subject_id"])
        .eq("student_id", student_id)
        .execute()
    )

    # ---------- Already enrolled ----------
    if check.data:

        st.markdown(
            """
            <div style="
                text-align:center;
                padding:15px 10px;
            ">
                <div style="
                    width:70px;
                    height:70px;
                    border-radius:50%;
                    background:#E8F8EF;
                    display:flex;
                    align-items:center;
                    justify-content:center;
                    margin:0 auto 15px auto;
                    font-size:32px;
                ">
                    ✓
                </div>

                <h3 style="margin-bottom:5px;">
                    Already Enrolled!
                </h3>

                <p style="color:#888;">
                    You are already registered for this subject.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div style="
                background:#F8FAFC;
                border:1px solid #E5E7EB;
                border-radius:12px;
                padding:14px;
                margin-bottom:15px;
            ">
                <div style="font-size:12px;color:#64748B;">
                    SUBJECT
                </div>
                <div style="font-size:16px;font-weight:600;color:#1E293B;">
                    {subject['name']}
                </div>
                <div style="font-size:12px;color:#64748B;margin-top:5px;">
                    Code: {subject_code}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("Got it!", type="primary", use_container_width=True):
            st.query_params.clear()
            st.rerun()

        return

    # ---------- Enrollment UI ----------
    st.markdown(
        """
        <div style="
            text-align:center;
            padding:10px 5px 20px 5px;
        ">
            <div style="
                width:75px;
                height:75px;
                border-radius:22px;
                background:linear-gradient(135deg,#E0F2FE,#DBEAFE);
                display:flex;
                align-items:center;
                justify-content:center;
                margin:0 auto 15px auto;
                font-size:34px;
            ">
                📚
            </div>

            <h3 style="margin-bottom:6px;">
                Join Your Class
            </h3>

            <p style="color:#888;font-size:14px;">
                You're one step away from joining this subject.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    # ---------- Subject card ----------
    st.markdown(
        f"""
        <div style="
            background:linear-gradient(135deg,#F8FAFC,#EFF6FF);
            border:1px solid #DBEAFE;
            border-radius:16px;
            padding:18px;
            margin-bottom:15px;
        ">
            <div style="
                font-size:11px;
                font-weight:700;
                letter-spacing:1px;
                color:#64748B;
                margin-bottom:8px;
            ">
                SUBJECT DETAILS
            </div>

            <div style="
                font-size:20px;
                font-weight:700;
                color:#1E293B;
                margin-bottom:10px;
            ">
                {subject['name']}
            </div>

            <div style="
                display:inline-block;
                background:#DBEAFE;
                color:#1D4ED8;
                padding:5px 12px;
                border-radius:20px;
                font-size:12px;
                font-weight:600;
            ">
                {subject_code}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="
            text-align:center;
            color:#64748B;
            font-size:14px;
            margin-bottom:20px;
        ">
            Would you like to enroll in this subject?
        </p>
        """,
        unsafe_allow_html=True
    )

    # ---------- Action buttons ----------
    col1, col2 = st.columns(2, gap="small")

    with col1:
        if st.button(
            "Cancel",
            use_container_width=True
        ):
            st.query_params.clear()
            st.rerun()

    with col2:
        if st.button(
            "Enroll Now",
            type="primary",
            use_container_width=True
        ):

            try:
                with st.spinner("Enrolling you..."):
                    enroll_student_to_subject(
                        student_id,
                        subject["subject_id"]
                    )

                st.success("🎉 Successfully enrolled!")

                time.sleep(1)

                st.query_params.clear()
                st.rerun()

            except Exception as e:
                st.error(f"Enrollment failed: {e}")