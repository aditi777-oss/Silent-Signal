"""Demonstration cab booking page."""

import streamlit as st

from components.helpers import go_to, render_html, set_flash, status_badge_class
from components.ui import render_page_hero
from data.database import create_booking, get_bookings, get_locations, get_setting, is_member, update_booking_status
from data.sample_drivers import CAB_TYPES, drivers_for, estimate_eta, estimate_fare


def render_cabs():
    """Let students try a sample booking flow. No real drivers are connected."""
    render_page_hero(
        "Book a Cab",
        "Demonstration student cab booking",
        "Drivers, fares, and arrival times are sample data. Silent Signal does not dispatch real cabs in this prototype.",
    )

    if not is_member():
        st.info("Essential campus access stays free. Membership adds saved booking convenience, but you can still try this demo booking.")

    places = [place["name"] for place in get_locations()]
    commission = float(get_setting("commission_percent", "10"))

    pickup = st.selectbox("Pickup location", places, index=0)
    destination = st.selectbox("Destination", places, index=min(4, len(places) - 1))
    cab_type = st.selectbox("Cab type", CAB_TYPES)
    fare = estimate_fare(cab_type)
    eta = estimate_eta(cab_type)
    platform_cut = round(fare * commission / 100, 2)

    st.markdown("### Estimate")
    estimate_col, eta_col, cut_col = st.columns(3)
    estimate_col.metric("Estimated fare", f"₹{fare}")
    eta_col.metric("Estimated arrival", f"{eta} min")
    cut_col.metric("Prototype commission", f"₹{platform_cut}")
    st.caption(
        f"Example revenue model: fare ₹{fare}, commission {commission:.0f}%, platform revenue ₹{platform_cut}. "
        "This is demonstration maths only."
    )

    drivers = drivers_for(cab_type)
    if not drivers:
        st.warning("No sample drivers are listed for this cab type.")
        return

    driver_labels = [
        f"{driver['name']} · {driver['vehicle']} · rating {driver['rating']}"
        for driver in drivers
    ]
    chosen = st.selectbox("Available sample drivers", driver_labels)
    driver = drivers[driver_labels.index(chosen)]

    if pickup == destination:
        st.warning("Choose two different places for pickup and destination.")
    elif st.button("Confirm booking"):
        create_booking(pickup, destination, cab_type, driver, fare, eta)
        set_flash("success", "Demonstration booking confirmed. No real driver was notified.")
        st.rerun()

    st.markdown("### Booking history")
    bookings = get_bookings()
    if not bookings:
        st.info("No bookings yet.")
        return

    for booking in bookings:
        badge = status_badge_class(booking["status"])
        render_html(
            f"""
            <article class="ss-card">
                <div class="ss-place-top">
                    <h3>{booking['pickup']} → {booking['destination']}</h3>
                    <span class="ss-badge {badge}">{booking['status']}</span>
                </div>
                <p class="ss-place-area">{booking['cab_type']} · {booking['driver_name']} · rating {booking['rating']}</p>
                <p>{booking['vehicle']}</p>
                <p>Fare ₹{booking['fare']} · pickup estimate {booking['eta_minutes']} min · booked {booking['created_at']}</p>
            </article>
            """
        )
        action_col, complete_col = st.columns(2)
        if booking["status"] == "Confirmed":
            with action_col:
                if st.button("Cancel booking", key=f"cancel-{booking['id']}"):
                    update_booking_status(booking["id"], "Cancelled")
                    st.rerun()
            with complete_col:
                if st.button("Mark completed (demo)", key=f"complete-{booking['id']}"):
                    update_booking_status(booking["id"], "Completed")
                    st.rerun()

    if is_member():
        st.caption("Membership convenience: your recent bookings also appear on the student dashboard.")
    if st.button("Open Rewards Wallet"):
        go_to("rewards")
