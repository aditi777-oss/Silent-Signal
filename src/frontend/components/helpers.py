"""Small helpers shared by the homepage components."""

import base64
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"
VALID_PAGES = ("home", "explore", "reports", "about")


def get_current_page():
    """Read the current page name from the URL."""
    page = st.query_params.get("page", "home")
    if page not in VALID_PAGES:
        return "home"
    return page


def get_search_query():
    """Read the current search text from the URL."""
    return st.query_params.get("q", "")


def go_to(page, query=None):
    """Change the page, and optionally keep a search query in the URL."""
    st.query_params["page"] = page
    if query:
        st.query_params["q"] = query
    elif "q" in st.query_params:
        del st.query_params["q"]
    st.rerun()


def image_to_base64(filename):
    """Turn an image file into a base64 string for HTML display."""
    image_path = ASSETS_DIR / filename
    return base64.b64encode(image_path.read_bytes()).decode("utf-8")


def logo_icon_src():
    """Return a data URL for the cropped Silent Signal mark."""
    encoded = image_to_base64("logo_icon.png")
    return f"data:image/png;base64,{encoded}"


def logo_full_src():
    """Return a data URL for the full given logo."""
    encoded = image_to_base64("logo.jpg")
    return f"data:image/jpeg;base64,{encoded}"


def render_html(html):
    """Render custom HTML without Markdown treating indented tags as code."""
    st.html(html)
