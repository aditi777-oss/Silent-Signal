"""Explore Campus page with a Folium map and sample place cards."""

import folium
import streamlit as st
from streamlit_folium import st_folium

from components.helpers import get_search_query, go_to, render_html, set_flash, status_badge_class
from components.ui import render_page_hero
from data.campus_data import CATEGORIES, MAP_VIEW_CENTER, STATUSES, STATUS_COLORS, search_places
from data.database import get_locations, get_saved_locations, is_member, save_location


def _member():
    """Read membership without forcing pages to import two helpers."""
    return is_member()


def render_explore():
    """Show the interactive sample campus map and location cards."""
    query = get_search_query()
    places = get_locations()

    render_page_hero(
        "Explore Campus",
        "Sample VIT Bhopal accessibility map",
        "Pins are labelled sample placeholders. They are not surveyed building coordinates or verified access facts.",
    )

    search_col, category_col, status_col = st.columns([2.2, 1.3, 1.3])
    with search_col:
        typed_query = st.text_input("Search locations", value=query, placeholder="Search a sample place or category")
    with category_col:
        category = st.selectbox("Filter by category", ["All"] + CATEGORIES)
    with status_col:
        status = st.selectbox("Filter by status", ["All"] + STATUSES)

    if st.button("Apply search"):
        go_to("explore", query=typed_query.strip() or None)

    results = search_places(places, query=typed_query or query, category=category, status=status)

    campus_map = folium.Map(location=MAP_VIEW_CENTER, zoom_start=16, tiles="OpenStreetMap")
    for place in results:
        popup = (
            f"<b>{place['name']}</b><br>"
            f"{place['category']}<br>"
            f"Status: {place['status']}<br>"
            f"{place['data_label']}<br>"
            f"{place['note']}<br>"
            f"Last verified: {place['last_verified']}"
        )
        folium.Marker(
            location=[place["lat"], place["lng"]],
            popup=popup,
            tooltip=f"{place['name']} • {place['status']}",
            icon=folium.Icon(color=STATUS_COLORS.get(place["status"], "blue"), icon="info-sign"),
        ).add_to(campus_map)

    route_start = None
    route_end = None
    if len(places) >= 2:
        st.markdown("#### Sample route preview")
        st.caption("This draws a straight line between two sample pins. It is not a surveyed accessible route.")
        names = [place["name"] for place in places]
        route_col_a, route_col_b = st.columns(2)
        with route_col_a:
            start_name = st.selectbox("Route start", names, index=0)
        with route_col_b:
            end_name = st.selectbox("Route end", names, index=min(1, len(names) - 1))
        route_start = next(place for place in places if place["name"] == start_name)
        route_end = next(place for place in places if place["name"] == end_name)
        folium.PolyLine(
            locations=[
                [route_start["lat"], route_start["lng"]],
                [route_end["lat"], route_end["lng"]],
            ],
            color="#2563EB",
            weight=4,
            tooltip="Sample straight-line preview",
        ).add_to(campus_map)
        if _member():
            st.caption("Membership feature: you can save either place from the detail card below.")
        else:
            st.caption("Basic route preview stays free. Saving places is a membership convenience feature.")

    st_folium(campus_map, height=520, use_container_width=True, returned_objects=[])

    render_html(
        """
        <div class="ss-legend">
            <strong>Legend</strong>
            <span class="ss-badge ss-badge-good">Accessible</span>
            <span class="ss-badge ss-badge-warn">Partially Accessible</span>
            <span class="ss-badge ss-badge-limit">Inaccessible</span>
            <span class="ss-badge ss-badge-muted">Unverified</span>
            <p>Last verified: sample placeholders only. No campus survey is stored in this prototype.</p>
        </div>
        """
    )

    st.markdown(f"**{len(results)} sample place(s) shown**")
    if not results:
        st.info("No sample places match those filters. Try clearing the search or choosing All.")
        return

    selected_name = st.selectbox("Open a location detail card", [place["name"] for place in results])
    selected = next(place for place in results if place["name"] == selected_name)
    badge = status_badge_class(selected["status"])
    render_html(
        f"""
        <article class="ss-card">
            <div class="ss-place-top">
                <h3>{selected['name']}</h3>
                <span class="ss-badge {badge}">{selected['status']}</span>
            </div>
            <p class="ss-place-area">{selected['category']} · {selected['data_label']}</p>
            <p>{selected['note']}</p>
            <p><strong>Last verified:</strong> {selected['last_verified']}</p>
        </article>
        """
    )

    if _member():
        if st.button("Save this location"):
            save_location(selected["id"])
            set_flash("success", "Location saved to the student dashboard.")
            st.rerun()
    else:
        st.caption("Upgrade membership to save locations. Viewing this place stays free.")

    cards = []
    for place in results:
        badge = status_badge_class(place["status"])
        cards.append(
            f"""
            <article class="ss-card ss-place-card">
                <div class="ss-place-top">
                    <h3>{place['name']}</h3>
                    <span class="ss-badge {badge}">{place['status']}</span>
                </div>
                <p class="ss-place-area">{place['category']}</p>
                <p>{place['note']}</p>
                <p><strong>Last verified:</strong> {place['last_verified']}</p>
            </article>
            """
        )
    render_html(f'<div class="ss-grid ss-grid-2">{" ".join(cards)}</div>')

    saved = get_saved_locations()
    if saved:
        st.caption("Saved places: " + ", ".join(place["name"] for place in saved))
