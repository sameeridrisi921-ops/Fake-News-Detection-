from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash
from .database import get_connection

def create_user(db_path, name, email, password):
    con = get_connection(db_path)
    cur = con.cursor()
    pw = generate_password_hash(password)
    try:
        cur.execute(
            "INSERT INTO users(name,email,password_hash,created_at) VALUES(?,?,?,?)",
            (name, email.lower().strip(), pw, datetime.utcnow().isoformat())
        )
        con.commit()
        return True, None
    except Exception as e:
        return False, str(e)
    finally:
        con.close()

def authenticate_user(db_path, email, password):
    con = get_connection(db_path)
    cur = con.cursor()
    row = cur.execute("SELECT * FROM users WHERE email=?", (email.lower().strip(),)).fetchone()
    con.close()
    if not row:
        return None
    if check_password_hash(row["password_hash"], password):
        return dict(row)
    return None

def get_user_by_id(db_path, user_id):
    con = get_connection(db_path)
    cur = con.cursor()
    row = cur.execute("SELECT * FROM users WHERE id=?", (user_id,)).fetchone()
    con.close()
    return dict(row) if row else None