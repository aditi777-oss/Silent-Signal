"""Sample VIT Bhopal campus places for the Silent Signal prototype.

The project does not contain a verified campus survey. Every marker below is a
labelled sample placeholder used to demonstrate the map, filters and dashboards.
Coordinates are schematic offsets around a campus-area map view. They are not
surveyed building positions and must not be treated as real accessibility facts.
"""

# Approximate map-view centre for the VIT Bhopal area.
# This only opens the map. It is not a surveyed building coordinate.
MAP_VIEW_CENTER = (23.0775, 76.8515)

CATEGORIES = [
    "Academic blocks",
    "Library",
    "Laboratories",
    "Hostels",
    "Cafeteria and food courts",
    "Auditorium",
    "Sports facilities",
    "Campus entrance",
    "Parking",
    "Bus stops",
    "Cab pickup/drop-off points",
    "Ramps",
    "Staircases",
    "Elevators",
    "Accessible washrooms",
    "Wheelchair-accessible pathways",
    "Blocked pathways",
]

STATUSES = [
    "Accessible",
    "Partially Accessible",
    "Inaccessible",
    "Unverified",
]

STATUS_COLORS = {
    "Accessible": "green",
    "Partially Accessible": "orange",
    "Inaccessible": "red",
    "Unverified": "blue",
}


def _place(place_id, name, category, status, dlat, dlng, note):
    """Build one sample campus record with a clearly labelled placeholder pin."""
    return {
        "id": place_id,
        "name": name,
        "category": category,
        "status": status,
        "lat": round(MAP_VIEW_CENTER[0] + dlat, 6),
        "lng": round(MAP_VIEW_CENTER[1] + dlng, 6),
        "note": note,
        "last_verified": "Not verified — sample placeholder",
        "data_label": "Sample marker",
    }


# Schematic sample layout only. Positions are for demonstration on the map.
SAMPLE_CAMPUS_PLACES = [
    _place("ab1", "Sample Academic Block A", "Academic blocks", "Unverified", 0.0004, -0.0002, "Sample academic building. Entrance details have not been surveyed."),
    _place("ab2", "Sample Academic Block B", "Academic blocks", "Unverified", 0.0001, 0.0006, "Sample academic building. Lift and ramp status are unknown."),
    _place("library", "Sample Library", "Library", "Unverified", -0.0003, 0.0004, "Sample library pin. Confirm the real entrance on site."),
    _place("lab", "Sample Laboratory Block", "Laboratories", "Unverified", 0.0007, 0.0003, "Sample laboratory pin. Accessibility has not been checked."),
    _place("hostel-g", "Sample Hostel A", "Hostels", "Unverified", -0.0008, 0.0009, "Sample hostel pin. Do not treat this as a surveyed location."),
    _place("hostel-b", "Sample Hostel B", "Hostels", "Unverified", -0.0010, 0.0012, "Sample hostel pin. Do not treat this as a surveyed location."),
    _place("food", "Sample Food Court", "Cafeteria and food courts", "Unverified", -0.0005, 0.0008, "Sample food court pin. Step-free access is unverified."),
    _place("audi", "Sample Auditorium", "Auditorium", "Unverified", 0.0002, -0.0007, "Sample auditorium pin. Seating and entrance details are unknown."),
    _place("sports", "Sample Sports Ground", "Sports facilities", "Unverified", -0.0012, 0.0002, "Sample sports pin. Pathway conditions are unverified."),
    _place("gate", "Sample Campus Entrance", "Campus entrance", "Unverified", 0.0011, -0.0001, "Sample entrance pin. Drop-off and kerb details are unverified."),
    _place("parking", "Sample Parking Area", "Parking", "Unverified", 0.0009, -0.0006, "Sample parking pin. Accessible bay information is unknown."),
    _place("bus", "Sample Bus Stop", "Bus stops", "Unverified", 0.0010, 0.0003, "Sample bus stop pin. Shelter and kerb details are unverified."),
    _place("cab", "Sample Cab Pickup Point", "Cab pickup/drop-off points", "Unverified", 0.0008, 0.0001, "Sample cab point for the booking prototype. Not a live pickup zone."),
    _place("ramp", "Sample Ramp", "Ramps", "Partially Accessible", 0.0003, -0.0001, "Sample ramp status for the prototype only. Confirm on site."),
    _place("stairs", "Sample Staircase", "Staircases", "Inaccessible", 0.0002, 0.0001, "Sample staircase pin. Shown as inaccessible in this demo dataset."),
    _place("lift", "Sample Elevator", "Elevators", "Unverified", 0.00035, 0.00015, "Sample elevator pin. Working status has not been checked."),
    _place("washroom", "Sample Accessible Washroom", "Accessible washrooms", "Unverified", -0.0002, 0.0005, "Sample washroom pin. Availability is unverified."),
    _place("path", "Sample Step-free Pathway", "Wheelchair-accessible pathways", "Accessible", -0.0001, 0.0002, "Sample pathway status for the prototype only. Confirm on site."),
    _place("blocked", "Sample Blocked Pathway", "Blocked pathways", "Inaccessible", -0.0004, 0.0001, "Sample blocked path used to demonstrate reports and map filters."),
]


def search_places(places, query="", category="All", status="All"):
    """Filter sample places by search text, category and accessibility status."""
    cleaned = (query or "").strip().lower()
    results = []
    for place in places:
        if category != "All" and place["category"] != category:
            continue
        if status != "All" and place["status"] != status:
            continue
        haystack = " ".join(
            [place["name"], place["category"], place["status"], place["note"]]
        ).lower()
        if cleaned and cleaned not in haystack:
            continue
        results.append(place)
    return results
