"""Homepage hero section with headline, search, and call to action."""

import streamlit as st

from components.helpers import go_to, render_html


def render_hero():
    """Show the hero copy and a working location search form."""
    render_html(
        """
        <section class="ss-hero">
            <p class="ss-kicker">Access is a journey</p>
            <h1>Make the invisible barriers visible.</h1>
            <p class="ss-hero-copy">
                Silent Signal helps you find step-free entrances, compare clearer
                routes, and share what you notice so the next person can plan
                with more confidence.
            </p>
        </section>
        """
    )

    with st.form("hero-search", clear_on_submit=False):
        search_col, button_col = st.columns([3.2, 1.1], vertical_alignment="bottom")
        with search_col:
            query = st.text_input(
                "Search a location",
                placeholder="Search a building, stop, or campus area",
                label_visibility="visible",
            )
        with button_col:
            submitted = st.form_submit_button("Explore Map", use_container_width=True)

    if submitted:
        go_to("explore", query=query.strip() or None)

    render_html(
        """
        <p class="ss-hero-hint">Try “Library”, “Science Block”, or “Bus Stop”. Sample data is used for now.</p>
        """
    )
