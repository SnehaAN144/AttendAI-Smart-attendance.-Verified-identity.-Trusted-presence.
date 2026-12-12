"""Shared layout primitives. All visual rules live in src.theme."""
import streamlit as st


def style_background_home():
    return st.columns(2, gap="medium")


def style_background_dashboard():
    return st.columns(2, vertical_alignment="center", gap="medium")


def style_base_layout():
    return st.container(border=True)
