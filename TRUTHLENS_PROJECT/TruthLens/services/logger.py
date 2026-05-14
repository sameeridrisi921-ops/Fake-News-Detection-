from ..db.database import connect
from ..db.models import now_iso

def log(level: str, action: str, detail: str = ""):
    con = connect()
    cur = con.cursor()
    cur.execute(
        "INSERT INTO audit_logs(level,action,detail,created_at) VALUES(?,?,?,?)",
        (level.upper(), action, detail, now_iso())
    )
    con.commit()
    con.close()
