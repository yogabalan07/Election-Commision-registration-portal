import sqlite3
import os
from contextlib import contextmanager

DB_PATH = "instance/master_database.db"


def set_db_path(path):
    global DB_PATH
    DB_PATH = path


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@contextmanager
def db_cursor():
    conn = get_connection()
    try:
        cur = conn.cursor()
        yield cur
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def init_db(path):
    set_db_path(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    schema = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL CHECK(role IN ('admin','registrar','approver')),
        full_name TEXT,
        email TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        active INTEGER DEFAULT 1
    );

    CREATE TABLE IF NOT EXISTS booths (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        booth_number TEXT UNIQUE NOT NULL,
        name TEXT,
        constituency TEXT,
        address TEXT
    );

    CREATE TABLE IF NOT EXISTS voters (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        aadhaar TEXT UNIQUE NOT NULL,
        phone TEXT,
        email TEXT,
        age INTEGER,
        gender TEXT,
        address TEXT,
        constituency TEXT,
        booth_number TEXT,
        face_encoding BLOB,
        face_image BLOB,
        status TEXT DEFAULT 'pending' CHECK(status IN ('pending','approved','rejected')),
        registered_by INTEGER,
        approved_by INTEGER,
        rejection_reason TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (registered_by) REFERENCES users(id),
        FOREIGN KEY (approved_by) REFERENCES users(id)
    );

    CREATE TABLE IF NOT EXISTS audit_logs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        username TEXT,
        action TEXT NOT NULL,
        target_table TEXT,
        target_id INTEGER,
        ip_address TEXT,
        details TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );

    CREATE INDEX IF NOT EXISTS idx_voter_status ON voters(status);
    CREATE INDEX IF NOT EXISTS idx_voter_booth ON voters(booth_number);
    CREATE INDEX IF NOT EXISTS idx_voter_aadhaar ON voters(aadhaar);
    """
    conn = sqlite3.connect(path)
    conn.executescript(schema)

    # seed default admin
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM users")
    if cur.fetchone()[0] == 0:
        from utils.security import hash_password
        cur.execute(
            "INSERT INTO users (username, password_hash, role, full_name) VALUES (?,?,?,?)",
            ("admin", hash_password("admin123"), "admin", "System Administrator"),
        )
        conn.commit()
    conn.close()


def log_action(user_id, username, action, target_table=None, target_id=None, ip=None, details=None):
    with db_cursor() as cur:
        cur.execute(
            """INSERT INTO audit_logs (user_id, username, action, target_table, target_id, ip_address, details)
               VALUES (?,?,?,?,?,?,?)""",
            (user_id, username, action, target_table, target_id, ip, details),
        )
