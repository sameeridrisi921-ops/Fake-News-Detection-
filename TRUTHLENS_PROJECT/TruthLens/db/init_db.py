from datetime import datetime
from .database import get_connection

def init_db(db_path: str):
    con = get_connection(db_path)
    cur = con.cursor()

    # USERS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        created_at TEXT NOT NULL
    )
    """)

    # PREDICTIONS
    cur.execute("""
    CREATE TABLE IF NOT EXISTS predictions(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        input_type TEXT DEFAULT 'article',
        text TEXT NOT NULL,
        predicted_label TEXT NOT NULL,
        confidence REAL NOT NULL,
        fake_pct REAL NOT NULL,
        real_pct REAL NOT NULL,
        uncertain_pct REAL NOT NULL,
        model_used TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    # FEEDBACK
    cur.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        prediction_id INTEGER,
        user_id INTEGER,
        feedback_label TEXT NOT NULL,
        created_at TEXT NOT NULL,
        FOREIGN KEY(prediction_id) REFERENCES predictions(id),
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
    """)

    con.commit()

    # ✅ AUTO-MIGRATION: add missing columns if old DB exists
    def ensure_column(table, col, col_def):
        cols = [r["name"] for r in cur.execute(f"PRAGMA table_info({table})").fetchall()]
        if col not in cols:
            cur.execute(f"ALTER TABLE {table} ADD COLUMN {col} {col_def}")
            con.commit()

    ensure_column("predictions", "input_type", "TEXT DEFAULT 'article'")
    ensure_column("predictions", "fake_pct", "REAL DEFAULT 0")
    ensure_column("predictions", "real_pct", "REAL DEFAULT 0")
    ensure_column("predictions", "uncertain_pct", "REAL DEFAULT 0")
    ensure_column("predictions", "model_used", "TEXT DEFAULT 'unknown'")
    ensure_column("predictions", "created_at", "TEXT DEFAULT ''")

    ensure_column("users", "created_at", "TEXT DEFAULT ''")
    ensure_column("feedback", "created_at", "TEXT DEFAULT ''")

    con.close()