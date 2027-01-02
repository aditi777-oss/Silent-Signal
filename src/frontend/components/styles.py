"""Load the custom CSS used across the Silent Signal pages."""

from pathlib import Path

import streamlit as st


def apply_styles():
    """Inject the project stylesheet into the Streamlit page."""
    css_path = Path(__file__).resolve().parent.parent / "assets" / "styles.css"
    css = css_path.read_text(encoding="utf-8")
    st.html(f"<style>{css}</style>")
