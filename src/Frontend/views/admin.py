"""University administration dashboard."""

import pandas as pd
import plotly.express as px
import streamlit as st

from components.helpers import render_html, set_flash, status_badge_class
from components.ui import render_metrics, render_page_hero
from data.campus_data import STATUSES
from data.database import (
    approve_report,
    dashboard_stats,
    get_setting,
    reject_report,
    set_report_status,
    set_setting,
    update_location,
)


def _bar_chart(frame, x, y, title):
    """Create a Plotly bar chart in the Silent Signal colours."""
    figure = px.bar(frame, x=x, y=y, title=title, color_discrete_sequence=["#2563EB"])
    figure.update_layout(
        paper_bgcolor="#F8FAFC",
        plot_bgcolor="#FFFFFF",
        font_color="#080D1A",
        margin=dict(l=20, r=20, t=50, b=20),
    )
    st.plotly_chart(figure, width="stretch")


def render_admin():
    """Show moderation tools, campus management and revenue analytics."""
    stats = dashboard_stats()
    render_page_hero(
        "Admin Dashboard",
        "University accessibility overview",
        "All figures below come from this prototype database. They are not real VIT statistics.",
    )

    render_metrics(
        [
            {"label": "Locations mapped", "value": stats["locations_mapped"]},
            {"label": "Accessible", "value": stats["accessible"]},
            {"label": "Partially accessible", "value": stats["partial"]},
            {"label": "Inaccessible", "value": stats["inaccessible"]},
            {"label": "Unverified", "value": stats["unverified"]},
            {"label": "Reports submitted", "value": stats["reports_submitted"]},
            {"label": "Pending reports", "value": stats["pending_reports"]},
            {"label": "Approved reports", "value": stats["approved_reports"]},
            {"label": "Resolved reports", "value": stats["resolved_reports"]},
            {"label": "Rewards issued", "value": f"₹{stats['rewards_issued']}"},
            {"label": "Cab bookings", "value": stats["cab_bookings"]},
            {"label": "Cab commission", "value": f"₹{stats['cab_commission']}"},
            {"label": "Active subscriptions", "value": stats["active_subscriptions"]},
            {"label": "Subscription revenue", "value": f"₹{stats['subscription_revenue']}"},
        ]
    )

    status_frame = pd.DataFrame(
        {
            "Status": ["Accessible", "Partially Accessible", "Inaccessible", "Unverified"],
            "Places": [
                stats["accessible"],
                stats["partial"],
                stats["inaccessible"],
                stats["unverified"],
            ],
        }
    )
    report_frame = pd.DataFrame(
        {
            "Status": ["Pending", "Under Review", "Approved", "Rejected", "Resolved"],
            "Reports": [
                stats["pending_reports"],
                stats["under_review"],
                stats["approved_reports"],
                stats["rejected_reports"],
                stats["resolved_reports"],
            ],
        }
    )
    chart_left, chart_right = st.columns(2)
    with chart_left:
        _bar_chart(status_frame, "Status", "Places", "Sample accessibility status counts")
    with chart_right:
        _bar_chart(report_frame, "Status", "Reports", "Prototype report status counts")

    st.markdown("### Report moderation")
    for report in stats["reports"]:
        badge = status_badge_class(report["status"])
        render_html(
            f"""
            <article class="ss-card">
                <div class="ss-place-top">
                    <h3>#{report['id']} · {report['barrier_type']}</h3>
                    <span class="ss-badge {badge}">{report['status']}</span>
                </div>
                <p class="ss-place-area">{report['location']} · {report['building']}</p>
                <p>{report['description']}</p>
            </article>
            """
        )
        cols = st.columns(4)
        with cols[0]:
            if st.button("Mark under review", key=f"review-{report['id']}"):
                set_report_status(report["id"], "Under Review")
                st.rerun()
        with cols[1]:
            if st.button("Approve ₹50", key=f"approve-{report['id']}"):
                ok, message = approve_report(report["id"])
                set_flash("success" if ok else "warning", message)
                st.rerun()
        with cols[2]:
            reason = st.text_input("Rejection reason", key=f"reason-{report['id']}")
        with cols[3]:
            if st.button("Reject", key=f"reject-{report['id']}"):
                reject_report(report["id"], reason)
                set_flash("warning", "Report rejected. The reason is now visible to the student.")
                st.rerun()
            if st.button("Mark resolved", key=f"resolve-{report['id']}"):
                set_report_status(report["id"], "Resolved")
                set_flash("success", "Report marked resolved.")
                st.rerun()

    st.markdown("### Campus location management")
    location_names = {place["name"]: place for place in stats["locations"]}
    chosen_name = st.selectbox("Sample location", list(location_names))
    chosen = location_names[chosen_name]
    new_status = st.selectbox("Update sample status", STATUSES, index=STATUSES.index(chosen["status"]))
    new_note = st.text_area("Update sample note", value=chosen["note"])
    if st.button("Save location update"):
        update_location(chosen["id"], new_status, new_note)
        set_flash("success", "Sample location updated in the prototype database.")
        st.rerun()

    st.markdown("### Cab booking overview")
    commission = st.number_input(
        "Commission percentage",
        min_value=0.0,
        max_value=40.0,
        value=float(get_setting("commission_percent", "10")),
        step=1.0,
    )
    if st.button("Save commission setting"):
        set_setting("commission_percent", commission)
        set_flash("success", "Commission percentage saved for future demonstration bookings.")
        st.rerun()

    for booking in stats["bookings"]:
        st.write(
            f"• #{booking['id']} {booking['pickup']} → {booking['destination']} · "
            f"{booking['status']} · fare ₹{booking['fare']} · commission ₹{booking['commission_amount']}"
        )

    st.markdown("### Membership overview")
    student = stats["student"]
    st.write(
        f"Demo student: {student['name']} · status {student['membership_status']} · "
        f"renews {student['membership_renews'] or '—'}"
    )

    st.markdown("### Revenue analytics")
    st.caption("Prototype transactions are recorded only inside this demo database. Projections are hypothetical.")
    prototype_revenue = pd.DataFrame(
        {
            "Stream": [
                "Student subscriptions",
                "Cab commission",
                "Sponsored advertisements",
                "University licensing",
            ],
            "Prototype amount (₹)": [
                stats["subscription_revenue"],
                stats["cab_commission"],
                0,
                0,
            ],
        }
    )
    _bar_chart(prototype_revenue, "Stream", "Prototype amount (₹)", "Recorded prototype revenue")

    hypothetical = pd.DataFrame(
        {
            "Stream": [
                "Student subscriptions",
                "Cab commission",
                "Sponsored advertisements",
                "University licensing",
            ],
            "Hypothetical monthly projection (₹)": [5000, 2000, 1500, 10000],
        }
    )
    _bar_chart(
        hypothetical,
        "Stream",
        "Hypothetical monthly projection (₹)",
        "Hypothetical projections — not actual earnings",
    )
    st.info(
        f"Ad events in this prototype: {stats['ad_completed']} completed, {stats['ad_skipped']} skipped. "
        "No advertiser payment is recorded."
    )
