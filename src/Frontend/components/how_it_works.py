"""How It Works section for the homepage."""

from components.helpers import render_html

STEPS = [
    {
        "number": "1",
        "title": "Search",
        "text": "Find a sample campus place, stop, or facility before you travel.",
    },
    {
        "number": "2",
        "title": "Explore",
        "text": "Open the map to check category filters, status labels, and place notes.",
    },
    {
        "number": "3",
        "title": "Compare",
        "text": "Preview a sample route between two places. Paths are not surveyed yet.",
    },
    {
        "number": "4",
        "title": "Contribute",
        "text": "Report a barrier. Rewards are reviewed by an administrator first.",
    },
]


def render_how_it_works():
    """Render the four-step explanation of the product."""
    steps = []
    for step in STEPS:
        steps.append(
            f"""
            <article class="ss-card ss-step-card">
                <div class="ss-step-number">{step['number']}</div>
                <h3>{step['title']}</h3>
                <p>{step['text']}</p>
            </article>
            """
        )

    render_html(
        f"""
        <section class="ss-section">
            <div class="ss-section-heading">
                <p class="ss-kicker">How it works</p>
                <h2>Four simple steps from search to sharing</h2>
            </div>
            <div class="ss-grid ss-grid-4">
                {''.join(steps)}
            </div>
        </section>
        """
    )
