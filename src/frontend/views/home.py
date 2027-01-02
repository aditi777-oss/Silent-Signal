"""Homepage view."""

from components.features import render_features
from components.hero import render_hero
from components.how_it_works import render_how_it_works


def render_home():
    """Render the landing page sections."""
    render_hero()
    render_features()
    render_how_it_works()
