
import sqlite3

def connect_db():
    return sqlite3.connect("drone_security.db")


def create_table():
    conn = connect_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            frame_id INTEGER,
            time TEXT,
            location TEXT,
            object TEXT,
            description TEXT,
            alert TEXT
        )
    """)

    conn.commit()
    conn.close()


def save_event(frame_id, time, location, obj, description, alert):
    conn = connect_db()

    conn.execute("""
        INSERT INTO events
        (frame_id, time, location, object, description, alert)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (frame_id, time, location, obj, description, alert))

    conn.commit()
    conn.close()


def get_events():
    conn = connect_db()

    rows = conn.execute(
        "SELECT * FROM events"
    ).fetchall()

    conn.close()
    return rows

def clear_events():
    conn = connect_db()
    conn.execute("DELETE FROM events")
    conn.commit()
    conn.close()

def clear_events():
    conn = connect_db()
    conn.execute("DELETE FROM events")
    conn.commit()
    conn.close()
