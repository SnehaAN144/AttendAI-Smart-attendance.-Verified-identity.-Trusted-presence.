import streamlit as st
from src.pipelines.voice_pipeline import process_bulk_audio
from src.database.config import supabase
import pandas as pd
from src.components.dialog_attendance_results import show_attendance_result
from datetime import datetime


@st.dialog("Voice Attendance", width="large")
def voice_attendance_dialog(selected_subject_id):

    # =========================================
    # CUSTOM UI STYLING
    # =========================================

    st.markdown("""
    <style>
    .va-hero {
        background: linear-gradient(135deg, #EFF6FF 0%, #F5F3FF 100%);
        border: 1px solid #DBEAFE;
        border-radius: 18px;
        padding: 22px;
        margin-bottom: 20px;
    }

    .va-hero-title {
        font-size: 22px;
        font-weight: 750;
        color: #172554;
        margin-bottom: 8px;
    }

    .va-hero-text {
        font-size: 14px;
        color: #64748B;
        line-height: 1.7;
        margin-bottom: 0;
    }

    .va-stat-card {
        background: white;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 18px;
        transition: all 0.2s ease;
    }

    .va-stat-card:hover {
        border-color: #BFDBFE;
        box-shadow: 0 4px 16px rgba(37, 99, 235, 0.06);
    }

    .va-stat-icon {
        font-size: 24px;
        margin-bottom: 10px;
    }

    .va-stat-number {
        font-size: 30px;
        font-weight: 750;
        color: #0F172A;
        line-height: 1.1;
    }

    .va-stat-label {
        font-size: 13px;
        color: #64748B;
        margin-top: 7px;
    }

    .va-section-title {
        font-size: 18px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 4px;
    }

    .va-section-subtitle {
        font-size: 13px;
        color: #64748B;
        margin-bottom: 16px;
    }

    .va-instructions {
        background: #F8FAFC;
        border: 1px solid #E2E8F0;
        border-radius: 16px;
        padding: 18px;
        margin: 18px 0;
    }

    .va-instructions-title {
        font-weight: 700;
        color: #1E293B;
        font-size: 15px;
        margin-bottom: 15px;
    }

    .va-instruction {
        display: flex;
        gap: 12px;
        align-items: flex-start;
        margin-bottom: 12px;
        font-size: 13px;
        line-height: 1.6;
        color: #475569;
    }

    .va-instruction:last-child {
        margin-bottom: 0;
    }

    .va-step {
        min-width: 27px;
        height: 27px;
        border-radius: 8px;
        background: #E0F2FE;
        color: #0369A1;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 11px;
        font-weight: 700;
    }

    .va-record-card {
        background: linear-gradient(135deg, #F8FAFC, #F1F5F9);
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 20px;
        margin-top: 8px;
    }

    .va-record-title {
        font-size: 16px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 5px;
    }

    .va-record-subtitle {
        font-size: 13px;
        color: #64748B;
        margin-bottom: 12px;
    }

    .va-results-card {
        background: linear-gradient(135deg, #ECFDF5, #F0FDF4);
        border: 1px solid #BBF7D0;
        border-radius: 14px;
        padding: 16px;
        margin: 18px 0;
    }

    .va-results-title {
        font-size: 17px;
        font-weight: 700;
        color: #166534;
        margin-bottom: 5px;
    }

    .va-results-subtitle {
        font-size: 13px;
        color: #64748B;
    }

    </style>
    """, unsafe_allow_html=True)


    # =========================================
    # HERO SECTION
    # =========================================

    st.markdown("""
        <div class="va-hero">
            <div class="va-hero-title">
                🎙️ AI Voice Attendance
            </div>

            <p class="va-hero-text">
                Record classroom responses and let AttendAI analyze
                voice patterns to identify enrolled students.
                Review the detected attendance before saving.
            </p>
        </div>
    """, unsafe_allow_html=True)


    # =========================================
    # FETCH ENROLLED STUDENTS
    # =========================================

    enrolled_res = (
        supabase.table("subject_students")
        .select("*, students(*)")
        .eq("subject_id", selected_subject_id)
        .execute()
    )

    enrolled_students = enrolled_res.data or []

    total_students = len(enrolled_students)

    voice_profiles = [
        node["students"]
        for node in enrolled_students
        if node.get("students")
        and node["students"].get("voice_embedding")
    ]

    profile_count = len(voice_profiles)


    # =========================================
    # STATISTICS
    # =========================================

    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown(f"""
            <div class="va-stat-card">
                <div class="va-stat-icon">👥</div>
                <div class="va-stat-number">{total_students}</div>
                <div class="va-stat-label">Enrolled Students</div>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
            <div class="va-stat-card">
                <div class="va-stat-icon">🎤</div>
                <div class="va-stat-number">{profile_count}</div>
                <div class="va-stat-label">Registered Voice Profiles</div>
            </div>
        """, unsafe_allow_html=True)


    # =========================================
    # PROFILE COVERAGE
    # =========================================

    if total_students > 0:

        coverage = (profile_count / total_students) * 100

        st.markdown(
            f"""
            <div style="
                margin-top:15px;
                margin-bottom:5px;
                display:flex;
                justify-content:space-between;
                font-size:13px;
                color:#64748B;
            ">
                <span>Voice profile coverage</span>
                <b>{coverage:.0f}%</b>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.progress(coverage / 100)


    # =========================================
    # RECORDING GUIDELINES
    # =========================================

    st.markdown("""
        <div class="va-instructions">
            <div class="va-instructions-title">
                💡 Recording Guidelines
            </div>

            <div class="va-instruction">
                <div class="va-step">01</div>
                <div>
                    Ask students to say
                    <b>"I am present"</b> clearly.
                </div>
            </div>

            <div class="va-instruction">
                <div class="va-step">02</div>
                <div>
                    Keep background noise minimal and ensure
                    responses are clearly audible.
                </div>
            </div>

            <div class="va-instruction">
                <div class="va-step">03</div>
                <div>
                    Record classroom responses in a single
                    audio clip when appropriate.
                </div>
            </div>

            <div class="va-instruction">
                <div class="va-step">04</div>
                <div>
                    Review AI-generated attendance before
                    confirming the records.
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)


    # =========================================
    # AUDIO RECORDING
    # =========================================

    st.markdown("""
        <div class="va-section-title">
            Record Classroom Audio
        </div>

        <div class="va-section-subtitle">
            Capture student responses using your microphone.
        </div>
    """, unsafe_allow_html=True)

    audio_data = st.audio_input(
        "Start recording",
        key="voice_attendance_audio"
    )

    if audio_data:

        st.markdown("""
            <div style="
                background:#ECFDF5;
                border:1px solid #BBF7D0;
                border-radius:10px;
                padding:10px 14px;
                color:#166534;
                font-size:13px;
                margin:10px 0;
            ">
                ✓ Recording captured successfully. Ready for analysis.
            </div>
        """, unsafe_allow_html=True)


    # =========================================
    # ANALYSIS BUTTON
    # =========================================

    analyze_clicked = st.button(
        "🔍  Analyze Voices & Generate Attendance",
        type="primary",
        use_container_width=True,
        disabled=audio_data is None
    )


    # =========================================
    # PROCESS AUDIO
    # =========================================

    if analyze_clicked:

        if not enrolled_students:
            st.warning("No students are enrolled in this class.")
            return

        if not profile_count:
            st.error(
                "No enrolled students have registered voice profiles. "
                "Complete voice enrollment before running attendance."
            )
            return

        if audio_data is None:
            st.warning("Please record audio before analyzing.")
            return

        candidates_dict = {
            student["student_id"]: student["voice_embedding"]
            for student in voice_profiles
        }

        audio_bytes = audio_data.getvalue()

        try:

            with st.spinner(
                "Analyzing audio and matching voice profiles..."
            ):

                detected_scores = process_bulk_audio(
                    audio_bytes,
                    candidates_dict
                )

                results = []
                attendance_to_log = []

                current_timestamp = datetime.now().strftime(
                    "%Y-%m-%dT%H:%M:%S"
                )

                for node in enrolled_students:

                    student = node["students"]

                    if not student:
                        continue

                    student_id = student["student_id"]

                    score = detected_scores.get(
                        student_id,
                        0.0
                    )

                    is_present = bool(score > 0)

                    results.append({
                        "Name": student["name"],
                        "ID": student_id,
                        "Source": score if is_present else "-",
                        "Status": (
                            "✅ Present"
                            if is_present
                            else "❌ Absent"
                        )
                    })

                    attendance_to_log.append({
                        "student_id": student_id,
                        "subject_id": selected_subject_id,
                        "timestamp": current_timestamp,
                        "is_present": is_present
                    })

                df_results = pd.DataFrame(results)

                st.session_state.voice_attendance_results = (
                    df_results,
                    attendance_to_log
                )

                st.success("Voice analysis completed successfully!")

        except Exception as e:

            st.error(f"Voice analysis failed: {str(e)}")


    # =========================================
    # RESULTS
    # =========================================

    if st.session_state.get("voice_attendance_results"):

        st.markdown("""
            <div class="va-results-card">
                <div class="va-results-title">
                    ✓ Analysis Complete
                </div>

                <div class="va-results-subtitle">
                    Review the detected students and attendance
                    before saving the records.
                </div>
            </div>
        """, unsafe_allow_html=True)

        df_results, logs = (
            st.session_state.voice_attendance_results
        )

        show_attendance_result(
            df_results,
            logs
        )