
import streamlit as st
from pathlib import Path


def terapkan_tampilan():
    lokasi_css = (
        Path(__file__).parent
        / "assets"
        / "css"
        / "style.css"
    )

    with open(lokasi_css, encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )
