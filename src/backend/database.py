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

import time
from datetime import date, timedelta
from pathlib import Path

DB = Path(__file__).with_name("silent_signal.db")
COMMISSION_PERCENT = 10   # our share of each completed ride (change as needed)
REWARD = 50               # rupees for each verified report
PLAN_PRICE = 50           # rupees per 30 days, removes the ad
AD_SECONDS = 30

SCHEMA = """
CREATE TABLE IF NOT EXISTS app_users(
  id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
  is_admin INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS cabs(
  id INTEGER PRIMARY KEY, driver TEXT NOT NULL, vehicle_no TEXT NOT NULL UNIQUE,
  wheelchair_ok INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS rides(
  id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES app_users(id),
  cab_id INTEGER NOT NULL REFERENCES cabs(id), pickup TEXT NOT NULL, drop_at TEXT NOT NULL,
  fare REAL NOT NULL CHECK(fare > 0), commission REAL NOT NULL DEFAULT 0,
  status TEXT NOT NULL DEFAULT 'booked' CHECK(status IN ('booked','completed','cancelled')));
CREATE TABLE IF NOT EXISTS reports(
  id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES app_users(id),
  place TEXT NOT NULL, issue TEXT NOT NULL CHECK(issue IN ('lift','ramp','blockage')),
  details TEXT, status TEXT NOT NULL DEFAULT 'pending'
    CHECK(status IN ('pending','verified','rejected','fixed')),
  created TEXT DEFAULT CURRENT_TIMESTAMP);
-- only one open report per problem, so the same fault is not paid twice
CREATE UNIQUE INDEX IF NOT EXISTS one_open_report ON reports(place, issue)
  WHERE status IN ('pending','verified');
CREATE TABLE IF NOT EXISTS rewards(
  report_id INTEGER PRIMARY KEY REFERENCES reports(id), amount REAL NOT NULL,
  paid INTEGER NOT NULL DEFAULT 0);
CREATE TABLE IF NOT EXISTS subscriptions(
  id INTEGER PRIMARY KEY, user_id INTEGER NOT NULL REFERENCES app_users(id),
  amount REAL NOT NULL, starts TEXT NOT NULL, ends TEXT NOT NULL);
"""


def connect(path=DB):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript(SCHEMA)
    return db


def add_user(db, name, email, is_admin=False):
    with db:
        db.execute("INSERT OR IGNORE INTO app_users(name,email,is_admin) VALUES(?,?,?)",
                   (name, email, int(is_admin)))
    return db.execute("SELECT id FROM app_users WHERE email=?", (email,)).fetchone()[0]


def add_cab(db, driver, vehicle_no, wheelchair_ok=False):
    with db:
        db.execute("INSERT OR IGNORE INTO cabs(driver,vehicle_no,wheelchair_ok) VALUES(?,?,?)",
                   (driver, vehicle_no, int(wheelchair_ok)))


def book_cab(db, user_id, pickup, drop_at, fare, need_wheelchair=False):
    cab = db.execute("""SELECT id FROM cabs WHERE wheelchair_ok >= ? AND id NOT IN
        (SELECT cab_id FROM rides WHERE status='booked')""", (int(need_wheelchair),)).fetchone()
    if not cab:
        return None  # no suitable cab free
    with db:
        return db.execute("INSERT INTO rides(user_id,cab_id,pickup,drop_at,fare) VALUES(?,?,?,?,?)",
                          (user_id, cab[0], pickup, drop_at, fare)).lastrowid


def finish_ride(db, ride_id, cancelled=False):
    with db:
        db.execute("""UPDATE rides SET status=?, commission=ROUND(fare*?/100.0, 2)
            WHERE id=? AND status='booked'""",
                   ("cancelled" if cancelled else "completed",
                    0 if cancelled else COMMISSION_PERCENT, ride_id))


def report_issue(db, user_id, place, issue, details=""):
    try:
        with db:
            return db.execute("INSERT INTO reports(user_id,place,issue,details) VALUES(?,?,?,?)",
                              (user_id, place, issue, details)).lastrowid
    except sqlite3.IntegrityError:
        return None  # already reported, or invalid user or issue type


def review_report(db, report_id, admin_id, genuine):
    """An admin checks the report. The reward is created only if it is genuine."""
    admin = db.execute("SELECT 1 FROM app_users WHERE id=? AND is_admin=1", (admin_id,)).fetchone()
    row = db.execute("SELECT user_id FROM reports WHERE id=? AND status='pending'",
                     (report_id,)).fetchone()
    if not admin or not row or row[0] == admin_id:
        return False
    with db:
        db.execute("UPDATE reports SET status=? WHERE id=?",
                   ("verified" if genuine else "rejected", report_id))
        if genuine:
            db.execute("INSERT INTO rewards(report_id,amount) VALUES(?,?)", (report_id, REWARD))
    return True


def mark_fixed(db, report_id):
    with db:
        db.execute("UPDATE reports SET status='fixed' WHERE id=? AND status='verified'", (report_id,))


def is_subscribed(db, user_id):
    today = date.today().isoformat()
    return db.execute("SELECT 1 FROM subscriptions WHERE user_id=? AND starts<=? AND ends>?",
                      (user_id, today, today)).fetchone() is not None


def subscribe(db, user_id):
    """Call only after the payment has succeeded."""
    if is_subscribed(db, user_id):
        return
    start = date.today()
    with db:
        db.execute("INSERT INTO subscriptions(user_id,amount,starts,ends) VALUES(?,?,?,?)",
                   (user_id, PLAN_PRICE, start.isoformat(), (start + timedelta(30)).isoformat()))


def start_app(db, user_id, wait=time.sleep):
    if not is_subscribed(db, user_id):
        print(f"[Ad] {AD_SECONDS} seconds. Pay Rs {PLAN_PRICE}/month to remove ads.")
        wait(AD_SECONDS)
    print("Welcome to Silent Signal")


def money_summary(db):
    one = lambda q: db.execute(q).fetchone()[0]
    return {"commission": one("SELECT COALESCE(SUM(commission),0) FROM rides"),
            "subscriptions": one("SELECT COALESCE(SUM(amount),0) FROM subscriptions"),
            "rewards": one("SELECT COALESCE(SUM(amount),0) FROM rewards")}


if __name__ == "__main__":
    db = connect()
    print("New tables are ready in", DB.name)
    print(money_summary(db))
    db.close()
"""Backend. Keep with db_features.py, cab_routes.py and index.html. Run: py server.py"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import db_features as dbf
import cab_routes as cab

DB_PATH = dbf.DB
PAGE = Path(__file__).with_name("index.html")


def quote(index):
    if not 0 <= index < len(cab.PLACES):
        raise ValueError("Unknown destination")
    name, lat, lng = cab.PLACES[index]
    km, minutes, points, is_road = cab.road_route(lat, lng)
    return {"name": name, "km": round(km, 1), "points": points, "road": is_road,
            "fare": round(cab.BASE_FARE + cab.PER_KM * km)}


def handle(path, data):
    """Run one API action and return a dictionary."""
    if path == "/api/places":
        return {"places": [p[0] for p in cab.PLACES]}
    if path == "/api/route":
        return quote(int(data["index"]))
    name, email = data["name"].strip(), data["email"].strip().lower()
    if not name or "@" not in email:
        raise ValueError("Enter your name and a valid email")
    db = dbf.connect(DB_PATH)
    try:
        user = dbf.add_user(db, name, email)
        if path == "/api/book":
            q = quote(int(data["index"]))  # fare is worked out here, not by the browser
            if not q["road"]:
                raise ValueError("No road route right now, try again later")
            dbf.add_cab(db, "Sample Driver 1", "SAMPLE-01")
            dbf.add_cab(db, "Sample Driver 2", "SAMPLE-02", wheelchair_ok=True)
            ride = dbf.book_cab(db, user, cab.PICKUP[0], q["name"], q["fare"],
                                bool(data.get("wheelchair")))
            if ride is None:
                raise ValueError("No suitable cab is free")
            return {"ride": ride, "fare": q["fare"]}
        if path == "/api/finish":
            ride = int(data["ride"])
            if not db.execute("SELECT 1 FROM rides WHERE id=? AND user_id=?", (ride, user)).fetchone():
                raise ValueError("Ride not found")
            dbf.finish_ride(db, ride)
            return {"done": True}
        if path == "/api/report":
            report = dbf.report_issue(db, user, data["place"].strip(), data["issue"])
            if not data["place"].strip() or report is None:
                raise ValueError("Missing place, or this issue is already reported")
            return {"report": report}
        raise ValueError("Unknown request")
    finally:
        db.close()


class App(BaseHTTPRequestHandler):
    def send(self, code, body, kind="application/json"):
        self.send_response(code)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def api(self, data):
        try:
            self.send(200, json.dumps(handle(self.path, data)).encode())
        except (ValueError, KeyError, TypeError, AttributeError) as e:
            self.send(400, json.dumps({"error": str(e)}).encode())

    def do_GET(self):
        if self.path == "/":
            self.send(200, PAGE.read_bytes(), "text/html")
        else:
            self.api({})

    def do_POST(self):
        if self.headers.get("Content-Type") != "application/json":
            return self.send(415, b"{}")
        try:
            data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        except (ValueError, TypeError):
            return self.send(400, b'{"error": "Bad request"}')
        self.api(data)


if __name__ == "__main__":
    print("Open http://127.0.0.1:8000  (Ctrl+C to stop)")
    ThreadingHTTPServer(("127.0.0.1", 8000), App).serve_forever()


