"""Feature cards shown on the homepage."""

from components.helpers import render_html

FEATURES = [
    {
        "icon": "🗺️",
        "title": "Campus Mapping",
        "text": "Explore sample VIT Bhopal places, filters, and accessibility status labels.",
        "tone": "blue",
    },
    {
        "icon": "📝",
        "title": "Barrier Reports",
        "text": "Submit a barrier report. A ₹50 prototype reward is issued only after approval.",
        "tone": "cyan",
    },
    {
        "icon": "🚕",
        "title": "Student Cabs",
        "text": "Try a demonstration booking flow with sample drivers, fares, and commission.",
        "tone": "navy",
    },
    {
        "icon": "🎓",
        "title": "Membership",
        "text": "Essential access stays free. Membership adds convenience features for ₹50/month.",
        "tone": "slate",
    },
]


def render_features():
    """Render the four homepage feature cards."""
    cards = []
    for feature in FEATURES:
        cards.append(
            f"""
            <article class="ss-card ss-feature-card">
                <div class="ss-icon ss-icon-{feature['tone']}" aria-hidden="true">{feature['icon']}</div>
                <h3>{feature['title']}</h3>
                <p>{feature['text']}</p>
            </article>
            """
        )

    render_html(
        f"""
        <section class="ss-section">
            <div class="ss-section-heading">
                <p class="ss-kicker">What you can do</p>
                <h2>Tools for a more confident campus journey</h2>
            </div>
            <div class="ss-grid ss-grid-4">
                {''.join(cards)}
            </div>
        </section>
        """
    )
