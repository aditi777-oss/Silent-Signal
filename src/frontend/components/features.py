"""Feature cards shown on the homepage."""

from components.helpers import render_html

FEATURES = [
    {
        "icon": "🚪",
        "title": "Accessible Entrances",
        "text": "See which doors are step-free, which have ramps, and where a lift is nearby.",
        "tone": "blue",
    },
    {
        "icon": "🧭",
        "title": "Better Routes",
        "text": "Compare journeys that favour gentle slopes, clear paths, and fewer barriers.",
        "tone": "cyan",
    },
    {
        "icon": "💬",
        "title": "Community Reports",
        "text": "Share blocked paths, broken lifts, and helpful finds so others can plan ahead.",
        "tone": "navy",
    },
    {
        "icon": "🗺️",
        "title": "Campus Mapping",
        "text": "Explore buildings, stops, and facilities with accessibility notes in one place.",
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
                <h2>Tools for a more confident journey</h2>
            </div>
            <div class="ss-grid ss-grid-4">
                {''.join(cards)}
            </div>
        </section>
        """
    )
