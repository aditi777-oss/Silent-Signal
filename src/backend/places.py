wings = "2 wings, connected on 2nd and 5th floors. Lift near stairs."
dummy = " PLACEHOLDER location: drag to the real spot."

data = [
    ("🚪", "Main gate", 23.07799, 76.85172, dummy),
    ("🏫", "Academic Block 1", 23.07752, 76.85139, "Entrance, ramp, lift: not surveyed"),
    ("🏛️", "Academic Block 2", 23.07361, 76.85584, "Entrance, ramp, lift: not surveyed"),
    ("📚", "Library", 23.07375, 76.85600, "Listed on AB2 ground floor: confirm on site"),
    ("🍜", "Food court", 23.07245, 76.85772, "Accessibility: not surveyed"),
    ("🌸", "Girls' hostel", 23.07640, 76.85800, "Accessibility: not surveyed." + dummy),
    ("1️⃣", "Boys' Block 1", 23.07560, 76.85890, wings + dummy),
    ("2️⃣", "Boys' Block 2", 23.07560, 76.85950, wings + dummy),
    ("3️⃣", "Boys' Block 3", 23.07560, 76.86010, wings + dummy),
    ("4️⃣", "Boys' Block 4", 23.07560, 76.86070, wings + dummy),
    ("5️⃣", "Boys' Block 5", 23.07490, 76.86070, wings + dummy),
    ("6️⃣", "Boys' Block 6", 23.07490, 76.86010, wings + " Has table tennis and foosball." + dummy),
    ("7️⃣", "Boys' Block 7", 23.07490, 76.85950, wings + dummy),
    ("8️⃣", "Boys' Block 8", 23.07490, 76.85890, wings + dummy),
    ("🏐", "Volleyball court", 23.07525, 76.86080, "Near Blocks 4 and 5." + dummy),
    ("🏀", "Basketball court", 23.07590, 76.85950, "In front of Block 2." + dummy),
    ("🏢", "Central hostel office", 23.07525, 76.85920, dummy),
    ("🌳", "Garden", 23.07535, 76.85940, "Near central hostel office." + dummy),
    ("🍛", "Mayuri mess", 23.07515, 76.85940, "Veg: ground floor. Non-veg: first floor." + dummy),
    ("⚓", "Anchor mess", 23.07450, 76.85920, dummy),
    ("🍽️", "Safal mess", 23.07450, 76.86040, dummy),
]

places = [
    {"icon": icon, "name": name, "lat": lat, "lon": lon,
     "note": note.strip(), "step_free": "Unknown"}
    for icon, name, lat, lon, note in data
]