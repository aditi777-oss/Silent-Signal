"""Prototype membership page."""

import streamlit as st

from components.helpers import render_html, set_flash
from components.ui import render_page_hero
from data.database import MEMBERSHIP_PRICE, activate_membership, get_student, is_member


def render_membership():
    """Show free and paid access, plus a prototype upgrade flow."""
    student = get_student()
    member = is_member()
    status = "Active" if member else "Free"
    renews = student["membership_renews"] or "Not subscribed"

    render_page_hero(
        "Membership",
        "Silent Signal Membership: ₹50/month",
        "Essential accessibility information and emergency-relevant navigation stay free.",
    )

    render_html(
        f"""
        <section class="ss-grid ss-grid-2">
            <article class="ss-card">
                <h3>Free access</h3>
                <p>Essential accessibility information</p>
                <p>Basic campus map</p>
                <p>Barrier reporting</p>
                <p>Basic location search</p>
            </article>
            <article class="ss-card ss-price-card">
                <p class="ss-kicker">Membership</p>
                <h3>₹{MEMBERSHIP_PRICE}/month</h3>
                <p>Enhanced route-planning notes</p>
                <p>Saved locations</p>
                <p>Personal reporting dashboard extras</p>
                <p>Cab booking convenience features</p>
            </article>
        </section>
        <article class="ss-card">
            <h3>Subscription status</h3>
            <p><strong>Status:</strong> {status}</p>
            <p><strong>Started:</strong> {student['membership_started'] or '—'}</p>
            <p><strong>Renewal date:</strong> {renews}</p>
            <p><strong>Validity:</strong> {"30 days from the prototype start date" if member else "Free plan"}</p>
        </article>
        """
    )

    button_label = "Renew membership" if member else "Upgrade to membership"
    if st.button(button_label):
        activate_membership()
        set_flash("success", "Prototype membership updated. No real payment gateway was used.")
        st.rerun()

    st.caption("This button records a demonstration subscription only. It does not charge a card or UPI account.")
