"""Placeholder locations and reports for the homepage prototype.

These records are sample data only. They are not a live campus survey.
"""

SAMPLE_LOCATIONS = [
    {
        "id": "library",
        "name": "Central Library",
        "area": "North Campus",
        "entrance": "Step-free east entrance",
        "features": ["Ramp", "Automatic doors", "Lift"],
        "route_note": "Gentle slope from the main path",
        "status": "Accessible",
        "summary": "Quiet study spaces with a step-free route from the bus stop.",
    },
    {
        "id": "science",
        "name": "Science Block",
        "area": "East Campus",
        "entrance": "North door with a temporary ramp",
        "features": ["Ramp", "Tactile paving"],
        "route_note": "Use the courtyard path while the lift is being repaired",
        "status": "Partial",
        "summary": "Most labs are reachable, with one lift currently out of service.",
    },
    {
        "id": "union",
        "name": "Student Union",
        "area": "Central Campus",
        "entrance": "West ramp entrance",
        "features": ["Ramp", "Wide doors", "Accessible toilets"],
        "route_note": "Level path from the main square",
        "status": "Accessible",
        "summary": "Cafes, help desk, and event rooms with a clear step-free route.",
    },
    {
        "id": "sports",
        "name": "Sports Centre",
        "area": "South Campus",
        "entrance": "Courtyard accessible entrance",
        "features": ["Lift", "Accessible changing rooms"],
        "route_note": "Follow signs from the south car park",
        "status": "Accessible",
        "summary": "Pool and gym access through the courtyard entrance.",
    },
    {
        "id": "arts",
        "name": "Arts Building",
        "area": "West Campus",
        "entrance": "Main steps only",
        "features": ["Handrails"],
        "route_note": "Ask staff about the side goods lift",
        "status": "Limited",
        "summary": "The main entrance has steps. A side entrance is available on request.",
    },
    {
        "id": "bus-stop",
        "name": "Campus Bus Stop A",
        "area": "Main Gate",
        "entrance": "Raised kerb and shelter",
        "features": ["Tactile paving", "Seating", "Shelter"],
        "route_note": "Level crossing towards the library path",
        "status": "Accessible",
        "summary": "A useful starting point for step-free journeys across campus.",
    },
]

SAMPLE_REPORTS = [
    {
        "id": "r1",
        "title": "Lift out of service",
        "place": "Science Block",
        "category": "Lift",
        "status": "Open",
        "detail": "The main lift is unavailable. Use the courtyard ramp for now.",
        "time": "2 hours ago",
    },
    {
        "id": "r2",
        "title": "New ramp installed",
        "place": "Central Library",
        "category": "Entrance",
        "status": "Resolved",
        "detail": "A permanent ramp now leads to the east entrance doors.",
        "time": "Yesterday",
    },
    {
        "id": "r3",
        "title": "Path blocked by works",
        "place": "Student Union",
        "category": "Route",
        "status": "Open",
        "detail": "The usual path from the square is closed. Follow the blue signs.",
        "time": "3 hours ago",
    },
    {
        "id": "r4",
        "title": "Automatic door repaired",
        "place": "Sports Centre",
        "category": "Entrance",
        "status": "Resolved",
        "detail": "The courtyard doors are working again and open without force.",
        "time": "2 days ago",
    },
]


def _matches(query, *parts):
    """Return True when every search word appears in the joined text."""
    cleaned = (query or "").strip().lower()
    if not cleaned:
        return True
    haystack = " ".join(str(part) for part in parts).lower()
    return all(word in haystack for word in cleaned.split())


def search_locations(query):
    """Return locations whose name, area, or notes match the search text."""
    matches = []
    for location in SAMPLE_LOCATIONS:
        if _matches(
            query,
            location["name"],
            location["area"],
            location["entrance"],
            location["summary"],
            location["status"],
            " ".join(location["features"]),
        ):
            matches.append(location)
    return matches


def search_reports(query):
    """Return reports whose title, place, or detail match the search text."""
    matches = []
    for report in SAMPLE_REPORTS:
        if _matches(
            query,
            report["title"],
            report["place"],
            report["category"],
            report["detail"],
            report["status"],
        ):
            matches.append(report)
    return matches
