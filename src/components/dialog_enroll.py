from src.database.config import guarded
import streamlit as st
from src.database.db import enroll_student_to_subject, find_subject, is_enrolled

import time


@st.dialog("Enroll in Subject")
@guarded
def enroll_dialog():
    st.write('Enter the subject code provided by your teacher to enroll')
    join_code = st.text_input('Subject Code', placeholder='Eg. CS101')

    if st.button('Enroll now', type='primary', width='stretch'):
        if join_code:
            subjects = find_subject(join_code)
            if subjects:
                subject = subjects[0]
                student_id = st.session_state.student_data['student_id']

                if is_enrolled(student_id, subject['subject_id']):
                    st.warning('You are already enrolled in this program')
                else:
                    enroll_student_to_subject(student_id, subject['subject_id'])
                    st.success('Succesfully enrolled!')
                    time.sleep(1)
                    st.rerun()
            else:
                st.warning('Subject code not found.')
        else:
            st.warning('Please enter a subject code')