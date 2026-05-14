"""Export Utilities

For demonstration:
- export predictions to CSV for report
- export feedback to CSV

This is optional but makes the backend look more 'product like'.
"""

import csv
from pathlib import Path
from ..db.database import connect

def export_predictions_csv(out_path: str = "predictions_export.csv"):
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT id,user_id,content_type,model_used,final_label,confidence,created_at FROM predictions ORDER BY id DESC")
    rows = cur.fetchall()
    con.close()

    out = Path(out_path)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id","user_id","content_type","model_used","final_label","confidence","created_at"])
        for r in rows:
            w.writerow([r["id"], r["user_id"], r["content_type"], r["model_used"], r["final_label"], r["confidence"], r["created_at"]])
    return str(out)

def export_feedback_csv(out_path: str = "feedback_export.csv"):
    con = connect()
    cur = con.cursor()
    cur.execute("SELECT id,prediction_id,user_id,feedback_label,created_at FROM feedback ORDER BY id DESC")
    rows = cur.fetchall()
    con.close()

    out = Path(out_path)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id","prediction_id","user_id","feedback_label","created_at"])
        for r in rows:
            w.writerow([r["id"], r["prediction_id"], r["user_id"], r["feedback_label"], r["created_at"]])
    return str(out)
