"""Student dashboard."""

import streamlit as st

from components.helpers import go_to, render_html, status_badge_class
from components.ui import render_metrics, render_page_hero
from data.database import (
    get_bookings,
    get_notifications,
    get_reports,
    get_saved_locations,
    get_student,
    is_member,
    wallet_summary,
)


def render_student():
    """Show the demo student profile, wallet, reports, bookings and shortcuts."""
    student = get_student()
    wallet = wallet_summary()
    reports = get_reports(student_only=True)
    bookings = get_bookings()
    saved = get_saved_locations()
    notifications = get_notifications()

    render_page_hero(
        "Student Dashboard",
        f"Hello, {student['name']}",
        "This dashboard uses the prototype student profile and sample activity.",
    )
    render_metrics(
        [
            {"label": "Membership", "value": "Active" if is_member() else "Free"},
            {"label": "Wallet balance", "value": f"₹{wallet['total_earned']}"},
            {"label": "Reports", "value": len(reports)},
            {"label": "Cab bookings", "value": len(bookings)},
        ]
    )

    st.markdown("### Quick actions")
    action_cols = st.columns(4)
    actions = [
        ("Explore Campus", "explore"),
        ("Report Issue", "reports"),
        ("Book Cab", "cabs"),
        ("View Rewards", "rewards"),
    ]
    for column, (label, page) in zip(action_cols, actions):
        with column:
            if st.button(label, width="stretch"):
                go_to(page)

    left, right = st.columns(2)
    with left:
        st.markdown("### Recent accessibility reports")
        if not reports:
            st.info("No reports yet.")
        for report in reports[:4]:
            badge = status_badge_class(report["status"])
            render_html(
                f"""
                <article class="ss-card">
                    <div class="ss-place-top">
                        <h3>{report['barrier_type']}</h3>
                        <span class="ss-badge {badge}">{report['status']}</span>
                    </div>
                    <p>{report['location']} · {report['reported_at']}</p>
                </article>
                """
            )

        st.markdown("### Saved campus locations")
        if saved:
            for place in saved:
                st.write(f"• {place['name']} ({place['category']})")
        elif is_member():
            st.caption("No saved places yet. Save one from Explore Campus.")
        else:
            st.caption("Saved locations are a membership convenience feature.")

    with right:
        st.markdown("### Cab booking summary")
        if not bookings:
            st.info("No demonstration bookings yet.")
        for booking in bookings[:4]:
            st.write(
                f"• {booking['pickup']} → {booking['destination']} · {booking['status']} · ₹{booking['fare']}"
            )

        st.markdown("### Notifications")
        if not notifications:
            st.caption("No notifications yet.")
        for item in notifications:
            st.write(f"• {item['created_at']}: {item['message']}")
