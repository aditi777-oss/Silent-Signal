"""Barrier reporting page with the prototype reward workflow."""

from datetime import datetime
from pathlib import Path

import streamlit as st

from components.helpers import render_html, status_badge_class
from components.ui import render_metrics, render_page_hero
from data.database import UPLOAD_DIR, get_locations, get_reports, submit_report, wallet_summary

REPORT_CATEGORIES = [
    "Broken lift",
    "Blocked ramp",
    "Blocked wheelchair pathway",
    "Damaged pathway",
    "Missing accessibility signage",
    "Inaccessible entrance",
    "Other accessibility issues",
]


def _save_photo(uploaded_file):
    """Save an optional report photo and return its path."""
    if uploaded_file is None:
        return ""
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    safe_name = Path(uploaded_file.name).name.replace(" ", "_")
    stamp = datetime.now().strftime("%Y%m%d%H%M%S")
    target = UPLOAD_DIR / f"{stamp}_{safe_name}"
    target.write_bytes(uploaded_file.getbuffer())
    return str(target.relative_to(UPLOAD_DIR.parent.parent))


def render_reports():
    """Show the report form, reward note, and the student's report history."""
    render_page_hero(
        "Report a Barrier",
        "Share an accessibility issue",
        "Reports stay pending until an administrator reviews them. Rewards are not issued on submission.",
    )

    places = get_locations()
    place_names = [place["name"] for place in places]

    with st.form("barrier-report"):
        location = st.selectbox("Location", place_names)
        building = st.text_input("Building", placeholder="Sample Academic Block A")
        barrier_type = st.selectbox("Barrier type", REPORT_CATEGORIES)
        description = st.text_area("Description")
        photo = st.file_uploader("Optional photo upload", type=["png", "jpg", "jpeg"])
        reported_at = st.text_input(
            "Date and time",
            value=datetime.now().strftime("%Y-%m-%d %H:%M"),
        )
        submitted = st.form_submit_button("Submit report")

    if submitted:
        if not building.strip() or not description.strip():
            st.warning("Please add both a building and a short description.")
        else:
            photo_path = _save_photo(photo)
            ok, message = submit_report(
                location,
                building.strip(),
                barrier_type,
                description.strip(),
                photo_path,
                reported_at.strip(),
            )
            if ok:
                st.success(message)
            else:
                st.warning(message)

    wallet = wallet_summary()
    render_metrics(
        [
            {"label": "Your reports", "value": wallet["report_count"]},
            {"label": "Pending rewards", "value": f"₹{wallet['pending_rewards']}"},
            {"label": "Approved rewards", "value": f"₹{wallet['approved_rewards']}"},
        ]
    )

    st.markdown("### Your report history")
    reports = get_reports(student_only=True)
    if not reports:
        st.info("No reports yet.")
        return

    cards = []
    for report in reports:
        badge = status_badge_class(report["status"])
        reason = ""
        if report["status"] == "Rejected" and report["rejection_reason"]:
            reason = f"<p><strong>Rejection reason:</strong> {report['rejection_reason']}</p>"
        reward_note = "₹50 issued" if report["reward_issued"] else "No reward issued yet"
        cards.append(
            f"""
            <article class="ss-card ss-report-card">
                <div class="ss-place-top">
                    <h3>{report['barrier_type']}</h3>
                    <span class="ss-badge {badge}">{report['status']}</span>
                </div>
                <p class="ss-place-area">{report['location']} · {report['building']} · {report['reported_at']}</p>
                <p>{report['description']}</p>
                <p><strong>Reward:</strong> {reward_note}</p>
                {reason}
            </article>
            """
        )
    render_html(f'<div class="ss-grid ss-grid-2">{" ".join(cards)}</div>')
