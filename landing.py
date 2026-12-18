"""Responsive homepage served within Streamlit."""
from pathlib import Path
from base64 import b64encode
import streamlit as st
import streamlit.components.v1 as components

ASSETS = Path(__file__).parent / "assets"


def render_landing():
    st.markdown("""
    <style>
    [data-testid="stHeader"], [data-testid="stToolbar"], footer { display:none }
    .block-container {padding:0!important;max-width:none!important}
    [data-testid="stVerticalBlock"] {gap:0!important}
    iframe {display:block;width:100%!important;height:100dvh!important}
    </style>""", unsafe_allow_html=True)
    page = (ASSETS / "home.html").read_text(encoding="utf-8")
    portrait = b64encode((ASSETS / "priya.webp").read_bytes()).decode()
    components.html(page.replace("priya.webp", "data:image/webp;base64," + portrait),
                    height=800, scrolling=True)
