"""Homepage hero section with headline, search, and call to action."""

import streamlit as st

from components.helpers import go_to, render_html


def render_hero():
    """Show the hero copy and a working campus search form."""
    render_html(
        """
        <section class="ss-hero">
            <p class="ss-kicker">Make Every Campus Accessible</p>
            <h1>Make every journey easier.</h1>
            <p class="ss-hero-copy">
                Silent Signal helps students check sample campus access notes,
                report barriers, and plan a clearer route before they set out.
            </p>
        </section>
        """
    )

    with st.form("hero-search", clear_on_submit=False):
        search_col, button_col = st.columns([3.2, 1.1], vertical_alignment="bottom")
        with search_col:
            query = st.text_input(
                "Search a location",
                placeholder="Search a sample block, hostel, stop, or facility",
                label_visibility="visible",
            )
        with button_col:
            submitted = st.form_submit_button("Explore Map", width="stretch")

    if submitted:
        go_to("explore", query=query.strip() or None)

    render_html(
        """
        <p class="ss-hero-hint">Try “Library”, “Hostel”, or “Bus Stop”. Map pins are sample placeholders until a campus survey is added.</p>
        """
    )
