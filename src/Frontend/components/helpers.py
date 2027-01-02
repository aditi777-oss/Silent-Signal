"""Small helpers shared by the Silent Signal pages."""

import base64
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT_DIR / "assets"
VALID_PAGES = (
    "home",
    "explore",
    "reports",
    "cabs",
    "rewards",
    "membership",
    "student",
    "admin",
    "about",
)

PAGE_LABELS = {
    "home": "Home",
    "explore": "Explore Campus",
    "reports": "Report a Barrier",
    "cabs": "Book a Cab",
    "rewards": "Rewards Wallet",
    "membership": "Membership",
    "student": "Student Dashboard",
    "admin": "Admin Dashboard",
    "about": "About",
}


def init_session():
    """Create the session values used by navigation and the startup ad."""
    if "page" not in st.session_state:
        st.session_state.page = "home"
    if "ad_completed" not in st.session_state:
        st.session_state.ad_completed = False
    if "ad_started_at" not in st.session_state:
        st.session_state.ad_started_at = None
    if "ad_recorded" not in st.session_state:
        st.session_state.ad_recorded = False
    if "flash" not in st.session_state:
        st.session_state.flash = None


def ad_is_done():
    """Return True when the startup ad has already been skipped or finished."""
    return st.query_params.get("ad") == "done" or st.session_state.get("ad_completed", False)


def mark_ad_done():
    """Remember that the startup ad is finished, including across page links."""
    st.session_state.ad_completed = True
    st.query_params["ad"] = "done"


def get_current_page():
    """Read the current page from the URL, then keep it in session state."""
    page = st.query_params.get("page", st.session_state.get("page", "home"))
    if page not in VALID_PAGES:
        page = "home"
    st.session_state.page = page
    return page


def get_search_query():
    """Read the current search text from the URL."""
    return st.query_params.get("q", "")


def go_to(page, query=None):
    """Change the page, and optionally keep a search query in the URL."""
    if page not in VALID_PAGES:
        page = "home"
    st.session_state.page = page
    st.query_params["page"] = page
    if ad_is_done():
        st.query_params["ad"] = "done"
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


def set_flash(kind, message):
    """Store a short message so it can still appear after a page rerun."""
    st.session_state.flash = (kind, message)


def show_flash():
    """Display and clear the stored flash message, if one exists."""
    flash = st.session_state.pop("flash", None)
    if not flash:
        return
    kind, message = flash
    if kind == "success":
        st.success(message)
    elif kind == "error":
        st.error(message)
    else:
        st.warning(message)


def status_badge_class(status):
    """Return a CSS class for an accessibility or report status."""
    mapping = {
        "Accessible": "ss-badge-good",
        "Approved": "ss-badge-good",
        "Resolved": "ss-badge-good",
        "Completed": "ss-badge-good",
        "Active": "ss-badge-good",
        "Partially Accessible": "ss-badge-warn",
        "Pending": "ss-badge-warn",
        "Under Review": "ss-badge-warn",
        "Confirmed": "ss-badge-warn",
        "Free": "ss-badge-muted",
        "Inaccessible": "ss-badge-limit",
        "Rejected": "ss-badge-limit",
        "Cancelled": "ss-badge-limit",
        "Unverified": "ss-badge-muted",
    }
    return mapping.get(status, "ss-badge-muted")
