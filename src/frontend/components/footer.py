"""Footer with the Silent Signal logo and tagline."""

from components.helpers import logo_full_src, render_html


def render_footer():
    """Show the given logo and tagline at the bottom of every page."""
    render_html(
        f"""
        <footer class="ss-footer">
            <div class="ss-footer-brand">
                <img class="ss-footer-logo" src="{logo_full_src()}" alt="Silent Signal logo" />
                <div>
                    <strong>Silent Signal</strong>
                    <p>Make Every Journey Count</p>
                </div>
            </div>
            <p class="ss-footer-note">Prototype homepage with sample campus data. No live map yet.</p>
        </footer>
        """
    )
