

import streamlit as st
from PIL import Image
import numpy as np
import time

from src.ui.base_layout import (
    style_background_dashboard,
    style_base_layout
)

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.components.dialog_enroll import enroll_dialog
from src.components.subject_card import subject_card

from src.pipelines.face_pipeline import (
    predict_attendance,
    get_face_embeddings,
    train_classifier
)

from src.pipelines.voice_pipeline import get_voice_embedding

from src.database.db import (
    get_all_students,
    create_student,
    get_student_subjects,
    get_student_attendance,
    unenroll_student_to_subject
)


# =========================================
# STUDENT DASHBOARD
# =========================================

def student_dashboard():

    student_data = st.session_state.student_data
    student_id = student_data["student_id"]
    student_name = student_data["name"]

    # Header
    col1, col2 = st.columns([1, 1], vertical_alignment="center")

    with col1:
        header_dashboard()

    with col2:
        st.markdown(f"""
            <div class="student-welcome">
                <div class="student-welcome-label">STUDENT PORTAL</div>
                <div class="student-welcome-name">
                    Welcome, {student_name}
                </div>
                <div class="student-welcome-subtitle">
                    Your learning and attendance overview
                </div>
            </div>
        """, unsafe_allow_html=True)

        if st.button(
            "Logout",
            type="secondary",
            icon=":material/logout:",
            use_container_width=True,
            key="student_logout"
        ):
            st.session_state["is_logged_in"] = False
            st.session_state.pop("student_data", None)
            st.session_state.pop("user_role", None)
            st.rerun()

    st.divider()

    # Load student data
    with st.spinner("Loading your student dashboard..."):
        subjects = get_student_subjects(student_id) or []
        logs = get_student_attendance(student_id) or []

    # Calculate overall attendance
    total_classes = len(logs)
    attended_classes = sum(
        1 for log in logs if log.get("is_present")
    )

    attendance_percentage = (
        round((attended_classes / total_classes) * 100)
        if total_classes > 0 else 0
    )

    # =========================================
    # OVERVIEW SECTION
    # =========================================

    st.markdown("""
        <div class="student-section-heading">
            <div class="student-section-title">Your overview</div>
            <div class="student-section-subtitle">
                A quick look at your academic attendance
            </div>
        </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
            <div class="student-overview-card">
                <div class="student-overview-icon">📚</div>
                <div class="student-overview-value">{len(subjects)}</div>
                <div class="student-overview-label">Enrolled subjects</div>
            </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
            <div class="student-overview-card student-card-green">
                <div class="student-overview-icon">✅</div>
                <div class="student-overview-value">{attended_classes}</div>
                <div class="student-overview-label">Classes attended</div>
            </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
            <div class="student-overview-card student-card-purple">
                <div class="student-overview-icon">📊</div>
                <div class="student-overview-value">
                    {attendance_percentage}%
                </div>
                <div class="student-overview-label">
                    Overall attendance
                </div>
            </div>
        """, unsafe_allow_html=True)

    # =========================================
    # SUBJECTS SECTION
    # =========================================

    st.markdown("<div class='student-subjects-spacer'></div>",
                unsafe_allow_html=True)

    subject_col, action_col = st.columns(
        [1.5, 1],
        vertical_alignment="center"
    )

    with subject_col:
        st.markdown("""
            <div class="student-section-heading">
                <div class="student-section-title">
                    Your enrolled subjects
                </div>
                <div class="student-section-subtitle">
                    Manage your classrooms and track attendance.
                </div>
            </div>
        """, unsafe_allow_html=True)

    with action_col:
        if st.button(
            "Enroll in subject",
            type="primary",
            icon=":material/add:",
            use_container_width=True
        ):
            enroll_dialog()

    # Per-subject attendance statistics
    stats_map = {}

    for log in logs:
        sid = log["subject_id"]

        if sid not in stats_map:
            stats_map[sid] = {
                "total": 0,
                "attended": 0
            }

        stats_map[sid]["total"] += 1

        if log.get("is_present"):
            stats_map[sid]["attended"] += 1

    if not subjects:

        st.markdown("""
            <div class="student-empty-state">
                <div class="student-empty-icon">📚</div>
                <div class="student-empty-title">
                    No subjects yet
                </div>
                <div class="student-empty-description">
                    You haven't enrolled in any classrooms.
                    Join a subject to start tracking your attendance.
                </div>
            </div>
        """, unsafe_allow_html=True)

    else:

        cols = st.columns(2)

        for i, sub_node in enumerate(subjects):

            sub = sub_node["subjects"]

            if not sub:
                continue

            sid = sub["subject_id"]

            stats = stats_map.get(
                sid,
                {"total": 0, "attended": 0}
            )

            def unenroll_button(
                subject_id=sid,
                subject_name=sub["name"]
            ):
                if st.button(
                    "Unenroll from subject",
                    type="tertiary",
                    use_container_width=True,
                    icon=":material/person_remove:",
                    key=f"unenroll_{subject_id}"
                ):
                    unenroll_student_to_subject(
                        student_id,
                        subject_id
                    )

                    st.toast(
                        f"Unenrolled from {subject_name} successfully!"
                    )
                    st.rerun()

            with cols[i % 2]:

                subject_card(
                    name=sub["name"],
                    code=sub["subject_code"],
                    section=sub["section"],
                    stats=[
                        ("📅", "Total classes", stats["total"]),
                        ("✅", "Attended", stats["attended"]),
                    ],
                    footer_callback=unenroll_button
                )

    footer_dashboard()


# =========================================
# STUDENT FACE LOGIN
# =========================================

def student_login_screen():

    col1, col2 = st.columns(
        [1, 1],
        vertical_alignment="center"
    )

    with col1:
        header_dashboard()

    with col2:
        if st.button(
            "Back to Home",
            type="secondary",
            icon=":material/arrow_back:",
            use_container_width=True,
            key="student_back_home"
        ):
            st.session_state["login_type"] = None
            st.rerun()

    st.markdown("""
        <div class="face-login-heading">
            <div class="face-login-eyebrow">
                SECURE STUDENT ACCESS
            </div>
            <div class="face-login-title">
                Welcome back
            </div>
            <div class="face-login-description">
                Verify your identity using AI-powered facial recognition.
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Face recognition card
    with st.container(border=True):

        st.markdown("""
            <div class="face-camera-heading">
                <div class="face-camera-icon">👤</div>
                <div>
                    <div class="face-camera-title">
                        FaceID verification
                    </div>
                    <div class="face-camera-subtitle">
                        Position your face clearly inside the camera frame.
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        photo_source = st.camera_input(
            "Capture your face",
            key="student_face_login"
        )

        show_registration = False

        if photo_source:

            img = np.array(Image.open(photo_source).convert("RGB"))

            try:
                with st.spinner("Verifying your identity..."):

                    detected, all_ids, num_faces = predict_attendance(img)

                if num_faces == 0:

                    st.warning(
                        "No face detected. Please adjust your position "
                        "and try again."
                    )

                elif num_faces > 1:

                    st.warning(
                        "Multiple faces detected. Please ensure only "
                        "your face is visible."
                    )

                else:

                    if detected:

                        student_id = list(detected.keys())[0]

                        all_students = get_all_students() or []

                        student = next(
                            (
                                s for s in all_students
                                if s["student_id"] == student_id
                            ),
                            None
                        )

                        if student:

                            st.session_state.is_logged_in = True
                            st.session_state.user_role = "student"
                            st.session_state.student_data = student

                            st.toast(
                                f"Welcome back, {student['name']}!"
                            )

                            time.sleep(0.5)
                            st.rerun()

                        else:
                            st.error(
                                "Your face was recognized, but your "
                                "student account could not be found."
                            )

                    else:

                        st.info(
                            "We couldn't recognize your face. "
                            "You can register a new student profile below."
                        )

                        show_registration = True

            except Exception as e:
                st.error(f"Face verification failed: {str(e)}")

    # =========================================
    # NEW STUDENT REGISTRATION
    # =========================================

    if show_registration:

        st.markdown("""
            <div class="registration-heading">
                <div class="registration-title">
                    Create your student profile
                </div>
                <div class="registration-subtitle">
                    Register your face to securely access AttendAI.
                </div>
            </div>
        """, unsafe_allow_html=True)

        with st.container(border=True):

            new_name = st.text_input(
                "Full name",
                placeholder="Enter your full name",
                key="new_student_name"
            )

            st.markdown("""
                <div class="voice-enrollment-heading">
                    <div class="voice-enrollment-icon">🎙️</div>
                    <div>
                        <div class="voice-enrollment-title">
                            Optional voice enrollment
                        </div>
                        <div class="voice-enrollment-subtitle">
                            Register your voice for voice-based attendance.
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)

            audio_data = st.audio_input(
                "Record your voice",
                key="student_voice_enrollment"
            )

            st.caption(
                'Try saying: "I am present. My name is [your name]."'
            )

            if st.button(
                "Create student profile",
                type="primary",
                use_container_width=True,
                icon=":material/person_add:"
            ):

                if not new_name or not new_name.strip():

                    st.warning("Please enter your full name.")

                else:

                    try:

                        with st.spinner(
                            "Creating your secure student profile..."
                        ):

                            img = np.array(
                                Image.open(photo_source).convert("RGB")
                            )

                            encodings = get_face_embeddings(img)

                            if not encodings:

                                st.error(
                                    "Unable to capture your facial "
                                    "features. Please try another photo."
                                )

                            else:

                                face_emb = encodings[0].tolist()

                                voice_emb = None

                                if audio_data:
                                    voice_emb = get_voice_embedding(
                                        audio_data.getvalue()
                                    )

                                response_data = create_student(
                                    new_name.strip(),
                                    face_embedding=face_emb,
                                    voice_embedding=voice_emb
                                )

                                if response_data:

                                    train_classifier()

                                    st.session_state.is_logged_in = True
                                    st.session_state.user_role = "student"
                                    st.session_state.student_data = (
                                        response_data[0]
                                    )

                                    st.toast(
                                        f"Profile created! Welcome, {new_name}!"
                                    )

                                    time.sleep(0.5)
                                    st.rerun()

                                else:
                                    st.error(
                                        "Account creation failed. "
                                        "Please try again."
                                    )

                    except Exception as e:
                        st.error(f"Registration failed: {str(e)}")

    footer_dashboard()


# =========================================
# STUDENT SCREEN ROUTER
# =========================================

def student_screen():

    style_background_dashboard()
    style_base_layout()

    if "student_data" in st.session_state:
        student_dashboard()
        return

    student_login_screen()
