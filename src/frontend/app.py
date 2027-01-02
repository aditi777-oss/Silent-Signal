"""Silent Signal homepage built with Streamlit."""

import streamlit as st

from components.footer import render_footer
from components.helpers import get_current_page
from components.navbar import render_navbar
from components.styles import apply_styles
from views.about import render_about
from views.explore import render_explore
from views.home import render_home
from views.reports import render_reports


st.set_page_config(
    page_title="Silent Signal",
    page_icon="assets/logo.jpg",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_styles()

current_page = get_current_page()
render_navbar(current_page)

if current_page == "explore":
    render_explore()
elif current_page == "reports":
    render_reports()
elif current_page == "about":
    render_about()
else:
    render_home()

render_footer()
