"""About page for the Silent Signal prototype."""

from components.helpers import logo_full_src, render_html


def render_about():
    """Explain the product in plain language."""
    render_html(
        f"""
        <section class="ss-page-hero">
            <p class="ss-kicker">About</p>
            <h1>Make Every Campus Accessible. Make Every Journey Easier.</h1>
            <p>
                Silent Signal is a campus accessibility and mobility prototype for
                mapping, reporting, student travel support, and university review.
            </p>
        </section>
        <section class="ss-about-layout">
            <img src="{logo_full_src()}" alt="Silent Signal logo" class="ss-about-logo" />
            <div class="ss-card">
                <h2>What this prototype includes</h2>
                <p>
                    The app combines a sample campus map, barrier reporting with
                    reviewed ₹50 rewards, demonstration cab booking, a ₹50/month
                    membership, a startup advertisement, and student and admin dashboards.
                </p>
                <h2>What is still sample data</h2>
                <p>
                    Campus pins, accessibility statuses, drivers, bookings, and
                    revenue figures are demonstration records. They are not a live
                    VIT Bhopal survey, payment system, or cab service.
                </p>
                <h2>Access stays open</h2>
                <p>
                    Essential accessibility information, basic map search, and
                    barrier reporting remain available without membership. Ads can
                    be skipped at any time.
                </p>
            </div>
        </section>
        """
    )
