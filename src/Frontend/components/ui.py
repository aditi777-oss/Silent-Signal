"""Reusable page headings and metric cards."""

from html import escape

from components.helpers import render_html


def render_page_hero(kicker, title, description):
    """Show the standard page heading used across the product."""
    render_html(
        f"""
        <section class="ss-page-hero">
            <p class="ss-kicker">{escape(kicker)}</p>
            <h1>{escape(title)}</h1>
            <p>{escape(description)}</p>
        </section>
        """
    )


def render_metrics(items):
    """Show a row of dashboard metric cards.

    Each item is a dictionary with label, value and optional hint.
    """
    cards = []
    for item in items:
        hint = item.get("hint", "")
        hint_html = f"<small>{escape(str(hint))}</small>" if hint else ""
        cards.append(
            f"""
            <article class="ss-metric">
                <span>{escape(str(item['label']))}</span>
                <strong>{escape(str(item['value']))}</strong>
                {hint_html}
            </article>
            """
        )
    render_html(f'<div class="ss-metric-grid">{"".join(cards)}</div>')
