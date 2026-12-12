from html import escape
import streamlit as st
def subject_card(name, code, section, stats=None, footer_callback=None):
    name, code, section = (escape(str(v)) for v in (name, code, section))
    html = f"""
        <div class="subject">
        <h3>{name}</h3>
        <p>Code : <span>{code} </span> | Section : {section}</p>
        
        """
    
    if stats:
        html+= """
        <div class="stats">
        """
        for icon, label, value in stats:
            html+= f'<div class="stat">{icon} <b>{value}</b> {label} </div>'
        
        html+= "</div>"

    st.markdown(html + "</div>", unsafe_allow_html=True)

    if footer_callback:
        footer_callback()