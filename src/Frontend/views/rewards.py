"""Rewards wallet page."""

import streamlit as st

from components.helpers import render_html, status_badge_class
from components.ui import render_metrics, render_page_hero
from data.database import wallet_summary


def render_rewards():
    """Show wallet totals and reward history. Payouts are not processed."""
    wallet = wallet_summary()
    render_page_hero(
        "Rewards Wallet",
        "Prototype reward history",
        "Approved reports earn ₹50 in this demo wallet. Actual payouts are outside this frontend prototype.",
    )
    render_metrics(
        [
            {"label": "Total earned", "value": f"₹{wallet['total_earned']}"},
            {"label": "Pending rewards", "value": f"₹{wallet['pending_rewards']}"},
            {"label": "Approved rewards", "value": f"₹{wallet['approved_rewards']}"},
            {"label": "Number of reports", "value": wallet["report_count"]},
        ]
    )

    st.markdown("### Transaction history")
    if not wallet["transactions"]:
        st.info("No reward transactions yet.")
        return

    cards = []
    for item in wallet["transactions"]:
        badge = status_badge_class(item["kind"])
        cards.append(
            f"""
            <article class="ss-card">
                <div class="ss-place-top">
                    <h3>₹{item['amount']} · Report #{item['report_id']}</h3>
                    <span class="ss-badge {badge}">{item['kind']}</span>
                </div>
                <p class="ss-place-area">{item['created_at']}</p>
                <p>{item['note']}</p>
            </article>
            """
        )
    render_html(f'<div class="ss-grid ss-grid-2">{" ".join(cards)}</div>')
