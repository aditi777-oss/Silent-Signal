"""About page for the Silent Signal prototype."""

from components.helpers import logo_full_src, render_html


def render_about():
    """Explain the project in plain language."""
    render_html(
        f"""
        <section class="ss-page-hero">
            <p class="ss-kicker">About</p>
            <h1>Make Every Journey Count</h1>
            <p>
                Silent Signal is a friendly guide for people who want clearer
                information about accessible entrances, routes, and campus places.
            </p>
        </section>
        <section class="ss-about-layout">
            <img src="{logo_full_src()}" alt="Silent Signal logo" class="ss-about-logo" />
            <div class="ss-card">
                <h2>Why this exists</h2>
                <p>
                    A journey is easier when you know which door is step-free,
                    which path is blocked, and which route feels manageable.
                    Silent Signal brings those details together in one place.
                </p>
                <h2>What this prototype includes</h2>
                <p>
                    This homepage uses sample campus data. Search, navigation,
                    and reports work inside the app. Maps and a shared database
                    will be added in a later step.
                </p>
                <h2>Design notes</h2>
                <p>
                    The colours, rounded cards, and high-contrast text are chosen
                    to stay readable on phones and larger screens.
                </p>
            </div>
        </section>
        """
    )
