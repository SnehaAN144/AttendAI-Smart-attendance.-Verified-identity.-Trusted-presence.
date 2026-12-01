import streamlit as st
import html


def subject_card(name, code, section, stats=None, footer_callback=None):

    name = html.escape(str(name))
    code = html.escape(str(code))
    section = html.escape(str(section))

    card_html = f"""
    <div class="subject-card">

        <div class="subject-card-header">
            <div class="subject-icon">
                📚
            </div>

            <div class="subject-title-section">
                <h3 class="subject-name">{name}</h3>
                <div class="subject-meta">
                    <span class="subject-code">{code}</span>
                    <span class="subject-section">
                        Section {section}
                    </span>
                </div>
            </div>

            <div class="subject-card-indicator">
                <span class="indicator-dot"></span>
                Active
            </div>
        </div>
    """

    if stats:
        card_html += """
        <div class="subject-stats">
        """

        for icon, label, value in stats:

            icon = html.escape(str(icon))
            label = html.escape(str(label))
            value = html.escape(str(value))

            card_html += f"""
                <div class="subject-stat">
                    <div class="stat-icon">{icon}</div>

                    <div class="stat-content">
                        <div class="stat-value">{value}</div>
                        <div class="stat-label">{label}</div>
                    </div>
                </div>
            """

        card_html += """
        </div>
        """

    card_html += """
    </div>
    """

    st.markdown(card_html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()