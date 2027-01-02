"""Homepage view."""

from components.features import render_features
from components.hero import render_hero
from components.how_it_works import render_how_it_works
from components.ui import render_metrics
from data.database import dashboard_stats, is_member, wallet_summary


def render_home():
    """Render the landing page sections."""
    stats = dashboard_stats()
    wallet = wallet_summary()
    render_hero()
    render_metrics(
        [
            {"label": "Sample places", "value": stats["locations_mapped"], "hint": "Prototype map records"},
            {"label": "Open reports", "value": stats["pending_reports"] + stats["under_review"], "hint": "Awaiting review"},
            {"label": "Wallet", "value": f"₹{wallet['total_earned']}", "hint": "Approved prototype rewards"},
            {"label": "Membership", "value": "Active" if is_member() else "Free", "hint": "Essential access stays free"},
        ]
    )
    render_features()
    render_how_it_works()
