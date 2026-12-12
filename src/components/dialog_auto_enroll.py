from src.database.config import guarded
import streamlit as st
from src.database.db import enroll_student_to_subject, find_subject, is_enrolled

import time


@st.dialog("Quick Enrollment")
@guarded
def auto_enroll_dialog(subject_code):
    student_id = st.session_state.student_data['student_id']


    subjects = find_subject(subject_code)
    if not subjects:
        st.error('Subject Code not found!')
        if st.button('Close'):
            st.query_params.clear()
            st.rerun()
        return
    subject = subjects[0]

    if is_enrolled(student_id, subject['subject_id']):
        st.info('Youre already enrolled!')
        if st.button('Got it!'):
            st.query_params.clear()
            st.rerun()
        return
    st.markdown(f'Would you like to enroll in **{subject['name']}**?')

    col1, col2 = st.columns(2)

    with col1:
        if st.button('No thanks'):
            st.query_params.clear()
            st.rerun()
    with col2:
        if st.button('Yes enroll now!', type='primary', width='stretch'):
            enroll_student_to_subject(student_id, subject['subject_id'])
            st.success('Joined succesfully!')
            st.query_params.clear()
            time.sleep(2)
            st.rerun()