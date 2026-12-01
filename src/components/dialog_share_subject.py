
import streamlit as st
import segno
import io
import html


@st.dialog("Share your class", width="large")
def share_subject_dialog(subject_name, subject_code):

    app_domain = "https://snapclass-main.streamlit.app"
    join_url = f"{app_domain}/?join-code={subject_code}"

    safe_subject = html.escape(str(subject_name))
    safe_code = html.escape(str(subject_code))

    # Generate QR code
    qr = segno.make(join_url)

    out = io.BytesIO()
    qr.save(
        out,
        kind="png",
        scale=8,
        border=2,
        light="#FFFFFF",
        dark="#312E81"
    )

    st.markdown("""
        <div class="share-dialog-description">
            Invite students to your classroom with a link or QR code.
            Students can join instantly using their class code.
        </div>
    """, unsafe_allow_html=True)

    # Class information
    st.markdown(f"""
        <div class="share-class-card">
            <div class="share-class-icon">🎓</div>
            <div class="share-class-info">
                <div class="share-class-label">CLASSROOM</div>
                <div class="share-class-name">{safe_subject}</div>
                <div class="share-class-code-label">
                    Class Code
                </div>
                <div class="share-class-code">{safe_code}</div>
            </div>
            <div class="share-status-badge">
                <span class="share-status-dot"></span>
                Active
            </div>
        </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.15, 0.85], gap="large")

    # LINK SECTION
    with col1:

        st.markdown("""
            <div class="share-section-heading">
                <div class="share-section-icon">🔗</div>
                <div>
                    <div class="share-section-title">Share invitation</div>
                    <div class="share-section-subtitle">
                        Send the joining link to your students
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="share-link-label">CLASS JOIN LINK</div>',
                    unsafe_allow_html=True)

        st.code(join_url, language=None)

        st.markdown("""
            <div class="share-instruction-card">
                <span>💡</span>
                <div>
                    <b>Easy access</b><br>
                    Students can open this link to join your classroom.
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="share-link-label">JOIN CODE</div>',
                    unsafe_allow_html=True)

        st.code(subject_code, language=None)

        st.markdown("""
            <div class="share-share-note">
                Share the link through WhatsApp, email or your class group.
            </div>
        """, unsafe_allow_html=True)

    # QR SECTION
    with col2:

        st.markdown("""
            <div class="share-section-heading">
                <div class="share-section-icon">📱</div>
                <div>
                    <div class="share-section-title">Scan to join</div>
                    <div class="share-section-subtitle">
                        Quick access with camera
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="share-qr-card">', unsafe_allow_html=True)

        st.image(
            out.getvalue(),
            caption=None,
            use_container_width=True
        )

        st.markdown("""
            <div class="share-qr-caption">
                Open your phone camera and scan the QR code
            </div>
        """, unsafe_allow_html=True)

        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("""
            <div class="share-qr-footer">
                <span>🔒</span>
                <span>Secure classroom invitation</span>
            </div>
        """, unsafe_allow_html=True)
