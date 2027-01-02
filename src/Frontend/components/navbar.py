"""Top navigation bar with the logo and page links."""

from components.helpers import (
    PAGE_LABELS,
    VALID_PAGES,
    ad_is_done,
    get_search_query,
    logo_icon_src,
    render_html,
)


def render_navbar(current_page):
    """Show a horizontal navbar and highlight the current page."""
    query = get_search_query()
    links = []
    for page in VALID_PAGES:
        label = PAGE_LABELS[page]
        active_class = "active" if page == current_page else ""
        current_attr = 'aria-current="page"' if page == current_page else ""
        href = f"?page={page}"
        if ad_is_done():
            href += "&ad=done"
        if page == "explore" and query:
            href += f"&q={query}"
        links.append(
            f'<a class="ss-nav-link {active_class}" href="{href}" {current_attr}>{label}</a>'
        )

    render_html(
        f"""
        <header class="ss-navbar">
            <a class="ss-brand" href="?page=home{'&ad=done' if ad_is_done() else ''}">
                <img src="{logo_icon_src()}" alt="Silent Signal logo" />
                <span class="ss-brand-text">
                    <strong>Silent Signal</strong>
                    <small>Make Every Campus Accessible</small>
                </span>
            </a>
            <nav class="ss-nav-links" aria-label="Main">
                {''.join(links)}
            </nav>
        </header>
        """
    )
