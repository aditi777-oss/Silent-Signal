"""Startup advertisement screen for the prototype."""

import time

import streamlit as st

from components.helpers import go_to, logo_icon_src, mark_ad_done, render_html
from data.database import record_ad_event

AD_SECONDS = 30


def _complete_ad(event_type, next_page="home"):
    """Finish the ad experience and open the chosen page."""
    if not st.session_state.get("ad_recorded"):
        record_ad_event(event_type)
        st.session_state.ad_recorded = True
    mark_ad_done()
    go_to(next_page)


def render_ad_screen():
    """Show a clearly labelled demonstration ad with a skip option."""
    if st.session_state.ad_started_at is None:
        st.session_state.ad_started_at = time.time()
        record_ad_event("shown")

    elapsed = time.time() - st.session_state.ad_started_at
    remaining = max(0, AD_SECONDS - int(elapsed))
    progress = min(1.0, elapsed / AD_SECONDS)

    render_html(
        f"""
        <section class="ss-ad-screen">
            <img src="{logo_icon_src()}" alt="Silent Signal logo" />
            <p class="ss-kicker">Advertisement • demonstration content</p>
            <h1>Campus partner spotlight</h1>
            <p>
                This startup screen is a prototype advertisement. It is not a real
                sponsor campaign, and it never blocks essential accessibility information.
            </p>
            <div class="ss-ad-brand">Sponsor branding placeholder</div>
            <p class="ss-ad-timer">Continues in {remaining} seconds</p>
        </section>
        """
    )
    st.progress(progress, text="Ad completion indicator")

    skip_col, map_col = st.columns(2)
    with skip_col:
        if st.button("Skip advertisement", width="stretch"):
            _complete_ad("skipped", "home")
    with map_col:
        if st.button("Skip and open campus map", width="stretch"):
            _complete_ad("skipped", "explore")

    st.caption("Need accessibility details urgently? Use either skip button. The campus map stays free to open.")

    if remaining <= 0:
        _complete_ad("completed", "home")

    # Safe one-second refresh so the countdown can update without a busy loop.
    time.sleep(1)
    st.rerun()
