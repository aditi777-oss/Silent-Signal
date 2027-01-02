"""SQLite helpers for the Silent Signal prototype.

This database stores demonstration data only. It does not process real payments,
cab dispatch or reward payouts.
"""

import hashlib
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path

from data.campus_data import SAMPLE_CAMPUS_PLACES

ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "data" / "silent_signal.db"
UPLOAD_DIR = ROOT_DIR / "data" / "uploads"

STUDENT_ID = "student-demo"
REWARD_AMOUNT = 50
MEMBERSHIP_PRICE = 50


def now_text():
    """Return a readable timestamp for prototype records."""
    return datetime.now().strftime("%Y-%m-%d %H:%M")


def connect():
    """Open the prototype database."""
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def rows_to_dicts(rows):
    """Convert SQLite rows into ordinary dictionaries."""
    return [dict(row) for row in rows]


def fingerprint_for(location, building, barrier_type, description):
    """Create a stable key so the same report cannot be rewarded twice."""
    raw = "|".join(
        [
            STUDENT_ID,
            (location or "").strip().lower(),
            (building or "").strip().lower(),
            (barrier_type or "").strip().lower(),
            (description or "").strip().lower(),
        ]
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def init_db():
    """Create tables and seed labelled sample data on first run."""
    with connect() as connection:
        connection.executescript(
            """
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT
            );
            CREATE TABLE IF NOT EXISTS students (
                id TEXT PRIMARY KEY,
                name TEXT,
                email TEXT,
                membership_status TEXT,
                membership_started TEXT,
                membership_renews TEXT
            );
            CREATE TABLE IF NOT EXISTS campus_locations (
                id TEXT PRIMARY KEY,
                name TEXT,
                category TEXT,
                status TEXT,
                lat REAL,
                lng REAL,
                note TEXT,
                last_verified TEXT,
                data_label TEXT
            );
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                location TEXT,
                building TEXT,
                barrier_type TEXT,
                description TEXT,
                photo_path TEXT,
                reported_at TEXT,
                status TEXT,
                rejection_reason TEXT,
                fingerprint TEXT,
                reward_issued INTEGER DEFAULT 0,
                created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS reward_transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                report_id INTEGER,
                amount INTEGER,
                kind TEXT,
                note TEXT,
                created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS cab_bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                pickup TEXT,
                destination TEXT,
                cab_type TEXT,
                driver_name TEXT,
                vehicle TEXT,
                rating REAL,
                fare INTEGER,
                commission_percent REAL,
                commission_amount REAL,
                eta_minutes INTEGER,
                status TEXT,
                created_at TEXT
            );
            CREATE TABLE IF NOT EXISTS saved_locations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                location_id TEXT,
                UNIQUE(student_id, location_id)
            );
            CREATE TABLE IF NOT EXISTS notifications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                message TEXT,
                created_at TEXT,
                is_read INTEGER DEFAULT 0
            );
            CREATE TABLE IF NOT EXISTS membership_payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_id TEXT,
                amount INTEGER,
                created_at TEXT,
                note TEXT
            );
            CREATE TABLE IF NOT EXISTS ad_events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_type TEXT,
                created_at TEXT
            );
            """
        )
        _seed_if_needed(connection)


def _seed_if_needed(connection):
    """Insert sample records only when the database is empty."""
    student_count = connection.execute("SELECT COUNT(*) FROM students").fetchone()[0]
    if student_count:
        return

    connection.execute(
        "INSERT INTO settings(key, value) VALUES (?, ?)",
        ("commission_percent", "10"),
    )
    connection.execute(
        """
        INSERT INTO students(id, name, email, membership_status, membership_started, membership_renews)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (STUDENT_ID, "Demo Student", "student@example.com", "Free", "", ""),
    )

    for place in SAMPLE_CAMPUS_PLACES:
        connection.execute(
            """
            INSERT INTO campus_locations(
                id, name, category, status, lat, lng, note, last_verified, data_label
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                place["id"],
                place["name"],
                place["category"],
                place["status"],
                place["lat"],
                place["lng"],
                place["note"],
                place["last_verified"],
                place["data_label"],
            ),
        )

    sample_reports = [
        (
            "Sample Campus Entrance",
            "Sample Academic Block A",
            "Blocked ramp",
            "Sample report: a ramp is shown as blocked for demonstration.",
            "Pending",
            "",
            0,
        ),
        (
            "Sample Library",
            "Sample Library",
            "Broken lift",
            "Sample report: lift status is unknown and needs review.",
            "Under Review",
            "",
            0,
        ),
        (
            "Sample Food Court",
            "Sample Food Court",
            "Missing accessibility signage",
            "Sample report: signage is missing in this demo dataset.",
            "Approved",
            "",
            1,
        ),
        (
            "Sample Hostel A",
            "Sample Hostel A",
            "Other accessibility issues",
            "Sample report rejected to show the rejection reason flow.",
            "Rejected",
            "Photo and location details were incomplete in this sample.",
            0,
        ),
        (
            "Sample Blocked Pathway",
            "Sample Sports Ground",
            "Blocked wheelchair pathway",
            "Sample report marked resolved after a demo review.",
            "Resolved",
            "",
            1,
        ),
    ]

    for location, building, barrier, description, status, reason, rewarded in sample_reports:
        fingerprint = fingerprint_for(location, building, barrier, description)
        cursor = connection.execute(
            """
            INSERT INTO reports(
                student_id, location, building, barrier_type, description, photo_path,
                reported_at, status, rejection_reason, fingerprint, reward_issued, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                STUDENT_ID,
                location,
                building,
                barrier,
                description,
                "",
                now_text(),
                status,
                reason,
                fingerprint,
                rewarded,
                now_text(),
            ),
        )
        report_id = cursor.lastrowid
        if rewarded:
            connection.execute(
                """
                INSERT INTO reward_transactions(student_id, report_id, amount, kind, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    STUDENT_ID,
                    report_id,
                    REWARD_AMOUNT,
                    "Approved",
                    "Sample reward issued after approval.",
                    now_text(),
                ),
            )
        elif status in ("Pending", "Under Review"):
            connection.execute(
                """
                INSERT INTO reward_transactions(student_id, report_id, amount, kind, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    STUDENT_ID,
                    report_id,
                    REWARD_AMOUNT,
                    "Pending",
                    "Sample reward waiting for administrator review.",
                    now_text(),
                ),
            )

    connection.execute(
        """
        INSERT INTO cab_bookings(
            student_id, pickup, destination, cab_type, driver_name, vehicle, rating,
            fare, commission_percent, commission_amount, eta_minutes, status, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            STUDENT_ID,
            "Sample Campus Entrance",
            "Sample Hostel A",
            "Sedan",
            "Demo Driver A",
            "Sample sedan • MP 00 AB 1001",
            4.7,
            200,
            10,
            20,
            8,
            "Completed",
            now_text(),
        ),
    )
    connection.execute(
        """
        INSERT INTO notifications(student_id, message, created_at, is_read)
        VALUES (?, ?, ?, 0)
        """,
        (
            STUDENT_ID,
            "Welcome to the Silent Signal prototype. All campus pins are sample placeholders.",
            now_text(),
        ),
    )


def get_setting(key, default=""):
    """Read one prototype setting."""
    with connect() as connection:
        row = connection.execute(
            "SELECT value FROM settings WHERE key = ?", (key,)
        ).fetchone()
    return row["value"] if row else default


def set_setting(key, value):
    """Save one prototype setting."""
    with connect() as connection:
        connection.execute(
            "INSERT INTO settings(key, value) VALUES (?, ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value",
            (key, str(value)),
        )


def get_student():
    """Return the demo student profile."""
    with connect() as connection:
        row = connection.execute(
            "SELECT * FROM students WHERE id = ?", (STUDENT_ID,)
        ).fetchone()
    return dict(row)


def is_member():
    """Return True when the demo student has an active prototype membership."""
    student = get_student()
    return student["membership_status"] == "Active"


def activate_membership():
    """Start or renew the prototype membership. No real payment is taken."""
    started = datetime.now()
    renews = started + timedelta(days=30)
    with connect() as connection:
        connection.execute(
            """
            UPDATE students
            SET membership_status = ?, membership_started = ?, membership_renews = ?
            WHERE id = ?
            """,
            (
                "Active",
                started.strftime("%Y-%m-%d"),
                renews.strftime("%Y-%m-%d"),
                STUDENT_ID,
            ),
        )
        connection.execute(
            """
            INSERT INTO membership_payments(student_id, amount, created_at, note)
            VALUES (?, ?, ?, ?)
            """,
            (
                STUDENT_ID,
                MEMBERSHIP_PRICE,
                now_text(),
                "Prototype membership recorded. No real payment was processed.",
            ),
        )
    add_notification("Prototype membership is active for 30 days. No payment gateway was used.")


def get_locations():
    """Return all sample campus locations."""
    with connect() as connection:
        rows = connection.execute(
            "SELECT * FROM campus_locations ORDER BY category, name"
        ).fetchall()
    return rows_to_dicts(rows)


def update_location(location_id, status, note):
    """Update a sample location from the admin dashboard."""
    with connect() as connection:
        connection.execute(
            """
            UPDATE campus_locations
            SET status = ?, note = ?, last_verified = ?
            WHERE id = ?
            """,
            (status, note, "Updated in prototype admin • still sample data", location_id),
        )


def add_notification(message):
    """Store a dashboard notification for the demo student."""
    with connect() as connection:
        connection.execute(
            """
            INSERT INTO notifications(student_id, message, created_at, is_read)
            VALUES (?, ?, ?, 0)
            """,
            (STUDENT_ID, message, now_text()),
        )


def get_notifications(limit=8):
    """Return recent notifications."""
    with connect() as connection:
        rows = connection.execute(
            """
            SELECT * FROM notifications
            WHERE student_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (STUDENT_ID, limit),
        ).fetchall()
    return rows_to_dicts(rows)


def save_location(location_id):
    """Save a campus place for a member."""
    with connect() as connection:
        connection.execute(
            """
            INSERT OR IGNORE INTO saved_locations(student_id, location_id)
            VALUES (?, ?)
            """,
            (STUDENT_ID, location_id),
        )
    add_notification("A campus location was saved to your prototype dashboard.")


def get_saved_locations():
    """Return saved sample places."""
    with connect() as connection:
        rows = connection.execute(
            """
            SELECT campus_locations.*
            FROM saved_locations
            JOIN campus_locations ON campus_locations.id = saved_locations.location_id
            WHERE saved_locations.student_id = ?
            ORDER BY campus_locations.name
            """,
            (STUDENT_ID,),
        ).fetchall()
    return rows_to_dicts(rows)


def submit_report(location, building, barrier_type, description, photo_path, reported_at):
    """Save a new report as Pending. Rewards are not issued here."""
    fingerprint = fingerprint_for(location, building, barrier_type, description)
    with connect() as connection:
        existing = connection.execute(
            """
            SELECT id, status FROM reports
            WHERE fingerprint = ? AND status != 'Rejected'
            """,
            (fingerprint,),
        ).fetchone()
        if existing:
            return False, "This looks like a duplicate report, so it was not submitted again."

        cursor = connection.execute(
            """
            INSERT INTO reports(
                student_id, location, building, barrier_type, description, photo_path,
                reported_at, status, rejection_reason, fingerprint, reward_issued, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, ?)
            """,
            (
                STUDENT_ID,
                location,
                building,
                barrier_type,
                description,
                photo_path or "",
                reported_at,
                "Pending",
                "",
                fingerprint,
                now_text(),
            ),
        )
        report_id = cursor.lastrowid
        connection.execute(
            """
            INSERT INTO reward_transactions(student_id, report_id, amount, kind, note, created_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                STUDENT_ID,
                report_id,
                REWARD_AMOUNT,
                "Pending",
                "Reward stays pending until an administrator approves the report.",
                now_text(),
            ),
        )
    add_notification("Your report was submitted and is pending review. No reward has been issued yet.")
    return True, "Report submitted. Status: Pending. A ₹50 reward is issued only after approval."


def get_reports(student_only=False):
    """Return reports for the student or the admin dashboard."""
    query = "SELECT * FROM reports"
    params = []
    if student_only:
        query += " WHERE student_id = ?"
        params.append(STUDENT_ID)
    query += " ORDER BY id DESC"
    with connect() as connection:
        rows = connection.execute(query, params).fetchall()
    return rows_to_dicts(rows)


def set_report_status(report_id, status):
    """Move a report into Under Review or Resolved without issuing a reward."""
    with connect() as connection:
        connection.execute(
            "UPDATE reports SET status = ? WHERE id = ?",
            (status, report_id),
        )


def approve_report(report_id):
    """Approve a report and issue ₹50 once."""
    with connect() as connection:
        report = connection.execute(
            "SELECT * FROM reports WHERE id = ?", (report_id,)
        ).fetchone()
        if report is None:
            return False, "Report not found."
        if report["reward_issued"]:
            connection.execute(
                "UPDATE reports SET status = 'Approved', rejection_reason = '' WHERE id = ?",
                (report_id,),
            )
            return False, "This report was already rewarded, so a second reward was blocked."

        connection.execute(
            """
            UPDATE reports
            SET status = 'Approved', rejection_reason = '', reward_issued = 1
            WHERE id = ?
            """,
            (report_id,),
        )
        connection.execute(
            """
            UPDATE reward_transactions
            SET kind = 'Approved', note = 'Reward issued after administrator approval.'
            WHERE report_id = ? AND kind = 'Pending'
            """,
            (report_id,),
        )
        already = connection.execute(
            """
            SELECT id FROM reward_transactions
            WHERE report_id = ? AND kind = 'Approved'
            """,
            (report_id,),
        ).fetchone()
        if already is None:
            connection.execute(
                """
                INSERT INTO reward_transactions(student_id, report_id, amount, kind, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
                """,
                (
                    report["student_id"],
                    report_id,
                    REWARD_AMOUNT,
                    "Approved",
                    "Reward issued after administrator approval.",
                    now_text(),
                ),
            )
    add_notification(f"Report #{report_id} was approved. ₹{REWARD_AMOUNT} was added to the prototype wallet.")
    return True, f"Report approved. ₹{REWARD_AMOUNT} prototype reward issued."


def reject_report(report_id, reason):
    """Reject a report and keep the reason visible to the student."""
    cleaned = (reason or "").strip() or "No reason provided."
    with connect() as connection:
        connection.execute(
            """
            UPDATE reports
            SET status = 'Rejected', rejection_reason = ?
            WHERE id = ?
            """,
            (cleaned, report_id),
        )
        connection.execute(
            """
            UPDATE reward_transactions
            SET kind = 'Rejected', note = ?
            WHERE report_id = ? AND kind = 'Pending'
            """,
            (cleaned, report_id),
        )
    add_notification(f"Report #{report_id} was rejected: {cleaned}")
    return True, "Report rejected."


def wallet_summary():
    """Calculate wallet totals from reward transactions."""
    reports = get_reports(student_only=True)
    with connect() as connection:
        rows = connection.execute(
            """
            SELECT * FROM reward_transactions
            WHERE student_id = ?
            ORDER BY id DESC
            """,
            (STUDENT_ID,),
        ).fetchall()
    transactions = rows_to_dicts(rows)
    approved = sum(item["amount"] for item in transactions if item["kind"] == "Approved")
    pending = sum(item["amount"] for item in transactions if item["kind"] == "Pending")
    return {
        "total_earned": approved,
        "pending_rewards": pending,
        "approved_rewards": approved,
        "report_count": len(reports),
        "transactions": transactions,
    }


def create_booking(pickup, destination, cab_type, driver, fare, eta_minutes):
    """Save a demonstration cab booking."""
    commission_percent = float(get_setting("commission_percent", "10"))
    commission_amount = round(fare * commission_percent / 100, 2)
    with connect() as connection:
        connection.execute(
            """
            INSERT INTO cab_bookings(
                student_id, pickup, destination, cab_type, driver_name, vehicle, rating,
                fare, commission_percent, commission_amount, eta_minutes, status, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                STUDENT_ID,
                pickup,
                destination,
                cab_type,
                driver["name"],
                driver["vehicle"],
                driver["rating"],
                fare,
                commission_percent,
                commission_amount,
                eta_minutes,
                "Confirmed",
                now_text(),
            ),
        )
    add_notification("A demonstration cab booking was confirmed. No real driver was dispatched.")


def get_bookings():
    """Return cab bookings for the demo student."""
    with connect() as connection:
        rows = connection.execute(
            "SELECT * FROM cab_bookings ORDER BY id DESC"
        ).fetchall()
    return rows_to_dicts(rows)


def update_booking_status(booking_id, status):
    """Cancel or complete a prototype booking."""
    with connect() as connection:
        connection.execute(
            "UPDATE cab_bookings SET status = ? WHERE id = ?",
            (status, booking_id),
        )
    add_notification(f"Booking #{booking_id} is now {status.lower()}.")


def record_ad_event(event_type):
    """Record a demonstration advertisement event."""
    with connect() as connection:
        connection.execute(
            "INSERT INTO ad_events(event_type, created_at) VALUES (?, ?)",
            (event_type, now_text()),
        )


def dashboard_stats():
    """Build admin statistics from the prototype database."""
    locations = get_locations()
    reports = get_reports()
    bookings = get_bookings()
    student = get_student()
    with connect() as connection:
        membership_revenue = connection.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM membership_payments"
        ).fetchone()[0]
        rewards_issued = connection.execute(
            "SELECT COALESCE(SUM(amount), 0) FROM reward_transactions WHERE kind = 'Approved'"
        ).fetchone()[0]
        ad_completed = connection.execute(
            "SELECT COUNT(*) FROM ad_events WHERE event_type = 'completed'"
        ).fetchone()[0]
        ad_skipped = connection.execute(
            "SELECT COUNT(*) FROM ad_events WHERE event_type = 'skipped'"
        ).fetchone()[0]

    completed_bookings = [item for item in bookings if item["status"] == "Completed"]
    commission_revenue = sum(item["commission_amount"] for item in completed_bookings)

    return {
        "locations_mapped": len(locations),
        "accessible": sum(1 for item in locations if item["status"] == "Accessible"),
        "partial": sum(1 for item in locations if item["status"] == "Partially Accessible"),
        "inaccessible": sum(1 for item in locations if item["status"] == "Inaccessible"),
        "unverified": sum(1 for item in locations if item["status"] == "Unverified"),
        "reports_submitted": len(reports),
        "pending_reports": sum(1 for item in reports if item["status"] == "Pending"),
        "under_review": sum(1 for item in reports if item["status"] == "Under Review"),
        "approved_reports": sum(1 for item in reports if item["status"] == "Approved"),
        "rejected_reports": sum(1 for item in reports if item["status"] == "Rejected"),
        "resolved_reports": sum(1 for item in reports if item["status"] == "Resolved"),
        "rewards_issued": rewards_issued,
        "cab_bookings": len(bookings),
        "completed_rides": len(completed_bookings),
        "cab_commission": commission_revenue,
        "active_subscriptions": 1 if student["membership_status"] == "Active" else 0,
        "subscription_revenue": membership_revenue,
        "ad_completed": ad_completed,
        "ad_skipped": ad_skipped,
        "locations": locations,
        "reports": reports,
        "bookings": bookings,
        "student": student,
    }
