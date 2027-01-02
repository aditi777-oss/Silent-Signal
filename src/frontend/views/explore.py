"""Explore page with sample locations and a map placeholder."""

import streamlit as st

from components.helpers import get_search_query, go_to, render_html
from data.sample_data import search_locations


STATUS_CLASS = {
    "Accessible": "ss-badge-good",
    "Partial": "ss-badge-warn",
    "Limited": "ss-badge-limit",
}


def render_explore():
    """Show a searchable list of sample places. Real maps come later."""
    query = get_search_query()

    render_html(
        """
        <section class="ss-page-hero">
            <p class="ss-kicker">Explore</p>
            <h1>Sample places around campus</h1>
            <p>Search the placeholder data below. A live map will be added later.</p>
        </section>
        """
    )

    with st.form("explore-search"):
        search_col, button_col = st.columns([3.2, 1.1], vertical_alignment="bottom")
        with search_col:
            typed_query = st.text_input(
                "Search locations",
                value=query,
                placeholder="Search a building, stop, or campus area",
                label_visibility="collapsed",
            )
        with button_col:
            submitted = st.form_submit_button("Search", use_container_width=True)

    if submitted:
        go_to("explore", query=typed_query.strip() or None)

    results = search_locations(query)
    heading = f"{len(results)} place(s) found"
    if query:
        heading = f"{len(results)} place(s) matching “{query}”"

    render_html(
        f"""
        <section class="ss-map-placeholder" aria-label="Map preview coming later">
            <div class="ss-map-grid"></div>
            <div class="ss-map-copy">
                <strong>Map preview</strong>
                <p>Live mapping is not connected yet. Use the sample cards to explore places.</p>
            </div>
        </section>
        <p class="ss-results-heading">{heading}</p>
        """
    )

    if not results:
        st.info("No sample places match that search. Try “Library” or “Campus”.")
        return

    cards = []
    for location in results:
        features = "".join(f"<li>{item}</li>" for item in location["features"])
        badge_class = STATUS_CLASS.get(location["status"], "ss-badge-warn")
        cards.append(
            f"""
            <article class="ss-card ss-place-card">
                <div class="ss-place-top">
                    <h3>{location['name']}</h3>
                    <span class="ss-badge {badge_class}">{location['status']}</span>
                </div>
                <p class="ss-place-area">{location['area']}</p>
                <p>{location['summary']}</p>
                <p><strong>Entrance:</strong> {location['entrance']}</p>
                <p><strong>Route note:</strong> {location['route_note']}</p>
                <ul class="ss-chip-list">{features}</ul>
            </article>
            """
        )

    render_html(f'<div class="ss-grid ss-grid-2">{"".join(cards)}</div>')
