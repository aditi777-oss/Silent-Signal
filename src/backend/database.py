import sqlite3

DB_NAME = "silent_signal.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

# Reset tables cleanly while developing (remove DROP lines once you have real user reports)
cur.executescript("""
DROP TABLE IF EXISTS route_feedback;
DROP TABLE IF EXISTS report_confirmations;
DROP TABLE IF EXISTS reports;
DROP TABLE IF EXISTS paths;
DROP TABLE IF EXISTS entrances;
DROP TABLE IF EXISTS places;

CREATE TABLE places (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    icon TEXT,
    name TEXT NOT NULL,
    category TEXT,
    lat REAL NOT NULL,
    lng REAL NOT NULL,
    notes TEXT,
    is_placeholder INTEGER NOT NULL DEFAULT 0,  -- 1 = placeholder location, 0 = real/placed
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE entrances (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    place_id INTEGER NOT NULL,
    label TEXT NOT NULL,
    lat REAL NOT NULL,
    lng REAL NOT NULL,
    is_step_free INTEGER,         -- 1 = yes, 0 = no, NULL = unknown
    has_ramp INTEGER,
    has_handrail INTEGER,
    has_elevator INTEGER,
    door_type TEXT,
    door_width_cm INTEGER,
    FOREIGN KEY (place_id) REFERENCES places(id)
);

CREATE TABLE paths (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_node TEXT NOT NULL,
    to_entrance_id INTEGER,
    surface_type TEXT,
    slope_level TEXT,
    has_stairs INTEGER,
    has_tactile_paving INTEGER,
    clear_signage INTEGER,
    landmarks TEXT,
    est_minutes REAL,
    active_obstacle TEXT,
    FOREIGN KEY (to_entrance_id) REFERENCES entrances(id)
);

CREATE TABLE reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    target_type TEXT NOT NULL,    -- 'place', 'entrance', or 'path'
    target_id INTEGER NOT NULL,
    feature_key TEXT NOT NULL,
    feature_value TEXT NOT NULL,
    note TEXT,
    photo_url TEXT,
    report_source TEXT,
    consent_given INTEGER NOT NULL DEFAULT 1,
    verification_status TEXT DEFAULT 'unverified',
    checked_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE report_confirmations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    report_id INTEGER NOT NULL,
    confirmed_value TEXT NOT NULL,
    confirmed_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (report_id) REFERENCES reports(id)
);

CREATE TABLE route_feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path_id INTEGER,
    was_accurate INTEGER NOT NULL,
    comment TEXT,
    submitted_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (path_id) REFERENCES paths(id)
);
""")

wings = "2 wings, connected on 2nd and 5th floors. Lift near stairs."
dummy = " PLACEHOLDER location: drag to the real spot."

raw_places = [
    ("🚪", "Main gate", "gate", 23.07799, 76.85172, dummy),
    ("🏫", "Academic Block 1", "academic", 23.07752, 76.85139, "Entrance, ramp, lift: not surveyed"),
    ("🏛️", "Academic Block 2", "academic", 23.07361, 76.85584, "Entrance, ramp, lift: not surveyed"),
    ("📚", "Library", "library", 23.07375, 76.85600, "Listed on AB2 ground floor: confirm on site"),
    ("🍜", "Food court", "food", 23.07245, 76.85772, "Accessibility: not surveyed"),
    ("🌸", "Girls' hostel", "hostel", 23.07640, 76.85800, "Accessibility: not surveyed." + dummy),

    ("1️⃣", "Boys' Block 1", "hostel", 23.07560, 76.85890, wings + dummy),
    ("2️⃣", "Boys' Block 2", "hostel", 23.07560, 76.85950, wings + dummy),
    ("3️⃣", "Boys' Block 3", "hostel", 23.07560, 76.86010, wings + dummy),
    ("4️⃣", "Boys' Block 4", "hostel", 23.07560, 76.86070, wings + dummy),
    ("5️⃣", "Boys' Block 5", "hostel", 23.07490, 76.86070, wings + dummy),
    ("6️⃣", "Boys' Block 6", "hostel", 23.07490, 76.86010, wings + " Has table tennis and foosball." + dummy),
    ("7️⃣", "Boys' Block 7", "hostel", 23.07490, 76.85950, wings + dummy),
    ("8️⃣", "Boys' Block 8", "hostel", 23.07490, 76.85890, wings + dummy),

    ("🏐", "Volleyball court", "sports", 23.07525, 76.86080, "Near Blocks 4 and 5." + dummy),
    ("🏀", "Basketball court", "sports", 23.07590, 76.85950, "In front of Block 2." + dummy),
    ("🏢", "Central hostel office", "office", 23.07525, 76.85920, dummy),
    ("🌳", "Garden", "landmark", 23.07535, 76.85940, "Near central hostel office." + dummy),
    ("🍛", "Mayuri mess", "food", 23.07515, 76.85940, "Veg: ground floor. Non-veg: first floor." + dummy),
    ("⚓", "Anchor mess", "food", 23.07450, 76.85920, dummy),
    ("🍽️", "Safal mess", "food", 23.07450, 76.86040, dummy),
]

for icon, name, category, lat, lng, notes in raw_places:
    is_placeholder = 1 if dummy.strip() in notes else 0
    clean_notes = notes.strip()
    cur.execute(
        """
        INSERT INTO places (icon, name, category, lat, lng, notes, is_placeholder)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (icon, name, category, lat, lng, clean_notes, is_placeholder),
    )

conn.commit()
print(f"Seeded {len(raw_places)} places into '{DB_NAME}'.")
conn.close()
