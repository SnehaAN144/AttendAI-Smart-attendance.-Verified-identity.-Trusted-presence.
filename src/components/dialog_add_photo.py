
import streamlit as st
from PIL import Image
import hashlib


@st.dialog("Add classroom photos", width="large")
def add_photos_dialog():

    # Initialize session state
    if "photo_tab" not in st.session_state:
        st.session_state.photo_tab = "camera"

    if "attendance_images" not in st.session_state:
        st.session_state.attendance_images = []

    if "processed_uploads" not in st.session_state:
        st.session_state.processed_uploads = set()

    st.markdown("""
        <div class="photo-dialog-intro">
            <p class="photo-dialog-description">
                Capture classroom images or upload photos to scan and
                automatically identify students for attendance.
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Photo collection summary
    photo_count = len(st.session_state.attendance_images)

    st.markdown(f"""
        <div class="photo-count-card">
            <div class="photo-count-icon">📸</div>
            <div>
                <div class="photo-count-number">{photo_count}</div>
                <div class="photo-count-label">
                    {"Photos ready for scanning" if photo_count != 1 else "Photo ready for scanning"}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

    # Camera / Upload tabs
    col1, col2 = st.columns(2)

    with col1:
        camera_selected = st.session_state.photo_tab == "camera"

        if st.button(
            "📷  Camera",
            type="primary" if camera_selected else "secondary",
            use_container_width=True,
            key="camera_tab_button"
        ):
            st.session_state.photo_tab = "camera"
            st.rerun()

    with col2:
        upload_selected = st.session_state.photo_tab == "upload"

        if st.button(
            "📁  Upload photos",
            type="primary" if upload_selected else "secondary",
            use_container_width=True,
            key="upload_tab_button"
        ):
            st.session_state.photo_tab = "upload"
            st.rerun()

    st.markdown("<div class='photo-tab-content'>", unsafe_allow_html=True)

    # CAMERA MODE
    if st.session_state.photo_tab == "camera":

        st.markdown("""
            <div class="photo-section-header">
                <div class="photo-section-title">Capture classroom</div>
                <div class="photo-section-subtitle">
                    Position the classroom clearly inside the camera frame.
                </div>
            </div>
        """, unsafe_allow_html=True)

        cam_photo = st.camera_input(
            "Take a classroom snapshot",
            key="dialog_cam"
        )

        if cam_photo:
            image_bytes = cam_photo.getvalue()
            image_hash = hashlib.md5(image_bytes).hexdigest()

            if image_hash not in st.session_state.processed_uploads:
                st.session_state.attendance_images.append(
                    Image.open(cam_photo).copy()
                )

                st.session_state.processed_uploads.add(image_hash)

                st.toast("Photo captured successfully!", icon="📸")

                st.rerun()

        st.markdown("""
            <div class="photo-tip">
                💡 <b>Tip:</b> Ensure students' faces are visible and
                lighting is sufficient for accurate recognition.
            </div>
        """, unsafe_allow_html=True)

    # UPLOAD MODE
    else:

        st.markdown("""
            <div class="photo-section-header">
                <div class="photo-section-title">Upload classroom images</div>
                <div class="photo-section-subtitle">
                    Select multiple images from your device.
                </div>
            </div>
        """, unsafe_allow_html=True)

        uploaded_files = st.file_uploader(
            "Choose classroom images",
            type=["jpg", "png", "jpeg"],
            accept_multiple_files=True,
            key="dialog_upload",
            label_visibility="collapsed"
        )

        if uploaded_files:

            newly_added = 0

            for file in uploaded_files:
                image_bytes = file.getvalue()
                image_hash = hashlib.md5(image_bytes).hexdigest()

                if image_hash not in st.session_state.processed_uploads:
                    st.session_state.attendance_images.append(
                        Image.open(file).copy()
                    )

                    st.session_state.processed_uploads.add(image_hash)
                    newly_added += 1

            if newly_added:
                st.toast(
                    f"{newly_added} photo(s) added successfully!",
                    icon="✅"
                )
                st.rerun()

        st.markdown("""
            <div class="photo-tip">
                💡 <b>Supported formats:</b> JPG, JPEG and PNG.
                You can select multiple classroom images at once.
            </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    # Preview of collected images
    if st.session_state.attendance_images:

        st.markdown("""
            <div class="photo-section-header">
                <div class="photo-section-title">Photos added</div>
                <div class="photo-section-subtitle">
                    Images collected for attendance scanning.
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.image(
            st.session_state.attendance_images,
            caption=[
                f"Classroom photo {i + 1}"
                for i in range(len(st.session_state.attendance_images))
            ],
            use_container_width=True
        )

    st.divider()

    # Footer actions
    col1, col2 = st.columns([1, 2])

    with col1:
        if st.button(
            "Clear photos",
            use_container_width=True,
            type="secondary",
            disabled=photo_count == 0
        ):
            st.session_state.attendance_images.clear()
            st.session_state.processed_uploads.clear()
            st.rerun()

    with col2:
        if st.button(
            "Done",
            type="primary",
            use_container_width=True
        ):
            st.rerun()
