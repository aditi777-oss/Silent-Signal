"""Silent Signal Streamlit prototype."""

import streamlit as st

from components.ad_screen import render_ad_screen
from components.footer import render_footer
from components.helpers import ad_is_done, get_current_page, init_session, mark_ad_done, show_flash
from components.navbar import render_navbar
from components.styles import apply_styles
from data.database import init_db
from views.about import render_about
from views.admin import render_admin
from views.cabs import render_cabs
from views.explore import render_explore
from views.home import render_home
from views.membership import render_membership
from views.reports import render_reports
from views.rewards import render_rewards
from views.student import render_student


st.set_page_config(
    page_title="Silent Signal",
    page_icon="assets/logo.jpg",
    layout="wide",
    initial_sidebar_state="collapsed",
)

apply_styles()
init_db()
init_session()
if ad_is_done():
    mark_ad_done()

# The startup ad can be skipped immediately, including for urgent map access.
if not st.session_state.ad_completed:
    render_ad_screen()
    st.stop()

current_page = get_current_page()
render_navbar(current_page)
show_flash()

page_views = {
    "home": render_home,
    "explore": render_explore,
    "reports": render_reports,
    "cabs": render_cabs,
    "rewards": render_rewards,
    "membership": render_membership,
    "student": render_student,
    "admin": render_admin,
    "about": render_about,
}
page_views.get(current_page, render_home)()

render_footer()
