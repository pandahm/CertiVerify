import sqlite3

DB_NAME = "certiverify.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS certificates (
            certificate_id TEXT PRIMARY KEY,
            student_name TEXT NOT NULL,
            usn TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            department TEXT,
            semester TEXT,
            academic_year TEXT,
            course TEXT,
            title TEXT NOT NULL,
            category TEXT,
            description TEXT,
            institution TEXT,
            authority TEXT,
            issue_date TEXT,
            expiry_date TEXT,
            grade TEXT,
            skills TEXT,
            status TEXT DEFAULT 'Valid'
        )
    """)
    conn.commit()
    conn.close()

def add_certificate(data):
    conn = get_connection()
    columns = ", ".join(data.keys())
    placeholders = ", ".join(["?"] * len(data))
    values = list(data.values())

    conn.execute(
        f"INSERT INTO certificates ({columns}) VALUES ({placeholders})",
        values
    )
    conn.commit()
    conn.close()

def get_certificates():
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM certificates ORDER BY rowid DESC"
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_certificate(certificate_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM certificates WHERE certificate_id = ?",
        (certificate_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None

def revoke_certificate(certificate_id):
    conn = get_connection()
    conn.execute(
        "UPDATE certificates SET status = 'Revoked' WHERE certificate_id = ?",
        (certificate_id,)
    )
    conn.commit()
    conn.close()

def delete_certificate(certificate_id):
    conn = get_connection()
    conn.execute(
        "DELETE FROM certificates WHERE certificate_id = ?",
        (certificate_id,)
    )
    conn.commit()
    conn.close()