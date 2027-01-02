"""Reports page with sample community updates."""

import streamlit as st

from components.helpers import get_search_query, render_html
from data.sample_data import SAMPLE_REPORTS, search_reports

STATUS_CLASS = {
    "Open": "ss-badge-warn",
    "Resolved": "ss-badge-good",
}


def render_reports():
    """Show sample reports and a local contribute form."""
    query = get_search_query()

    render_html(
        """
        <section class="ss-page-hero">
            <p class="ss-kicker">Reports</p>
            <h1>Community notes from recent journeys</h1>
            <p>These reports are sample data for the prototype. Nothing is saved to a server yet.</p>
        </section>
        """
    )

    if "local_reports" not in st.session_state:
        st.session_state.local_reports = []

    with st.expander("Add a sample report"):
        with st.form("report-form"):
            place = st.text_input("Place")
            title = st.text_input("What did you notice?")
            detail = st.text_area("Details")
            submitted = st.form_submit_button("Save report on this page")

        if submitted:
            if place.strip() and title.strip():
                st.session_state.local_reports.insert(
                    0,
                    {
                        "title": title.strip(),
                        "place": place.strip(),
                        "category": "Community",
                        "status": "Open",
                        "detail": detail.strip() or "No extra details added.",
                        "time": "Just now",
                    },
                )
                st.success("Report added to this session. It will disappear when the app restarts.")
            else:
                st.warning("Please add both a place and a short title.")

    sample_matches = search_reports(query)
    local_matches = []
    cleaned = (query or "").strip().lower()
    for report in st.session_state.local_reports:
        haystack = " ".join(
            [report["title"], report["place"], report["category"], report["detail"]]
        ).lower()
        if not cleaned or cleaned in haystack:
            local_matches.append(report)

    reports = local_matches + sample_matches
    if query:
        st.caption(f"Showing reports matching “{query}”.")

    if not reports:
        st.info("No sample reports match that search.")
        return

    cards = []
    for report in reports:
        badge_class = STATUS_CLASS.get(report["status"], "ss-badge-warn")
        cards.append(
            f"""
            <article class="ss-card ss-report-card">
                <div class="ss-place-top">
                    <h3>{report['title']}</h3>
                    <span class="ss-badge {badge_class}">{report['status']}</span>
                </div>
                <p class="ss-place-area">{report['place']} · {report['category']} · {report['time']}</p>
                <p>{report['detail']}</p>
            </article>
            """
        )

    render_html(f'<div class="ss-grid ss-grid-2">{" ".join(cards)}</div>')
