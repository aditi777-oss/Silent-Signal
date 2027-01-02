"""How It Works section for the homepage."""

from components.helpers import render_html

STEPS = [
    {
        "number": "1",
        "title": "Search",
        "text": "Enter a building, stop, or campus area to see what is nearby.",
    },
    {
        "number": "2",
        "title": "Explore",
        "text": "Open a place to check entrances, lifts, and useful route notes.",
    },
    {
        "number": "3",
        "title": "Compare",
        "text": "Look at more than one option and choose the journey that suits you.",
    },
    {
        "number": "4",
        "title": "Contribute",
        "text": "Add a report when something helps or gets in the way.",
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
