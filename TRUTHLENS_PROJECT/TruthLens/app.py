# app.py (TruthLens - UPDATED + FINAL)
# Run: python app.py

import os
import re
import sqlite3
from datetime import datetime, timedelta
from pathlib import Path
from functools import wraps

from flask import (
    Flask, render_template, request, redirect,
    url_for, flash, session, jsonify, abort
)
from werkzeug.security import generate_password_hash, check_password_hash

try:
    import joblib
except Exception:
    joblib = None


BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "truthlens.db"

ARTIFACTS_DIR = BASE_DIR / "artifacts"
CLAIM_MODEL_PATH = ARTIFACTS_DIR / "claim_model.joblib"
CLAIM_VECT_PATH = ARTIFACTS_DIR / "claim_vectorizer.joblib"
ARTICLE_MODEL_PATH = ARTIFACTS_DIR / "article_model.joblib"
ARTICLE_VECT_PATH = ARTIFACTS_DIR / "article_vectorizer.joblib"


def create_app():
    app = Flask(__name__)
    app.secret_key = os.environ.get("SECRET_KEY", "truthlens-secret-key-change-me")

    # ---------------- DB Helpers ----------------
    def db_connect():
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    def column_exists(cur, table, col):
        cur.execute(f"PRAGMA table_info({table})")
        cols = [r["name"] for r in cur.fetchall()]
        return col in cols

    def table_exists(cur, table):
        cur.execute("SELECT name FROM sqlite_master WHERE type='table' AND name=?", (table,))
        return cur.fetchone() is not None

    def ensure_schema_and_migrations():
        conn = db_connect()
        cur = conn.cursor()

        # ---------- Create tables ----------
        cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            phone TEXT DEFAULT '',
            password_hash TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS predictions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            input_text TEXT NOT NULL,
            input_type TEXT DEFAULT 'article',
            label TEXT NOT NULL,
            confidence REAL NOT NULL,
            real_pct REAL DEFAULT 0.0,
            fake_pct REAL DEFAULT 0.0,
            uncertain_pct REAL DEFAULT 0.0,
            model_used TEXT DEFAULT '',
            created_at TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS feedback(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            pred_id INTEGER,
            rating TEXT,
            comments TEXT,
            created_at TEXT NOT NULL
        )
        """)

        conn.commit()

        # ---------- USERS migrations ----------
        if table_exists(cur, "users"):
            if not column_exists(cur, "users", "phone"):
                cur.execute("ALTER TABLE users ADD COLUMN phone TEXT DEFAULT ''")
                conn.commit()

            if not column_exists(cur, "users", "password_hash"):
                cur.execute("ALTER TABLE users ADD COLUMN password_hash TEXT")
                conn.commit()

            if column_exists(cur, "users", "password"):
                rows = cur.execute("SELECT id, password, password_hash FROM users").fetchall()
                for r in rows:
                    if (r["password_hash"] is None or str(r["password_hash"]).strip() == "") and r["password"]:
                        cur.execute(
                            "UPDATE users SET password_hash=? WHERE id=?",
                            (generate_password_hash(r["password"]), r["id"])
                        )
                conn.commit()

            rows2 = cur.execute("SELECT id, password_hash FROM users").fetchall()
            for r in rows2:
                if r["password_hash"] is None or str(r["password_hash"]).strip() == "":
                    cur.execute(
                        "UPDATE users SET password_hash=? WHERE id=?",
                        (generate_password_hash("Temp@12345"), r["id"])
                    )
            conn.commit()

        # ---------- PREDICTIONS migrations ----------
        if table_exists(cur, "predictions"):
            if not column_exists(cur, "predictions", "input_type"):
                cur.execute("ALTER TABLE predictions ADD COLUMN input_type TEXT DEFAULT 'article'")
            if not column_exists(cur, "predictions", "real_pct"):
                cur.execute("ALTER TABLE predictions ADD COLUMN real_pct REAL DEFAULT 0.0")
            if not column_exists(cur, "predictions", "fake_pct"):
                cur.execute("ALTER TABLE predictions ADD COLUMN fake_pct REAL DEFAULT 0.0")
            if not column_exists(cur, "predictions", "uncertain_pct"):
                cur.execute("ALTER TABLE predictions ADD COLUMN uncertain_pct REAL DEFAULT 0.0")
            if not column_exists(cur, "predictions", "model_used"):
                cur.execute("ALTER TABLE predictions ADD COLUMN model_used TEXT DEFAULT ''")
            conn.commit()

        conn.close()

    ensure_schema_and_migrations()

    # ---------------- Auth Helpers ----------------
    def current_user():
        uid = session.get("user_id")
        if not uid:
            return None
        conn = db_connect()
        user = conn.execute("SELECT * FROM users WHERE id=?", (uid,)).fetchone()
        conn.close()
        return user

    def login_required(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not session.get("user_id"):
                flash("Please login to continue.", "warning")
                return redirect(url_for("login"))
            return fn(*args, **kwargs)
        return wrapper

    def normalize_text(text: str) -> str:
        if not text:
            return ""
        return " ".join(text.strip().split())

    def normalize_phone(phone: str) -> str:
        digits = re.sub(r"\D", "", phone or "")
        return digits

    def valid_email(email: str) -> bool:
        return bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email or ""))

    # ---------------- Model Loading ----------------
    def safe_load(path: Path):
        if joblib is None:
            return None
        if not path.exists():
            return None
        try:
            return joblib.load(path)
        except Exception:
            return None

    claim_model = safe_load(CLAIM_MODEL_PATH)
    claim_vect = safe_load(CLAIM_VECT_PATH)
    article_model = safe_load(ARTICLE_MODEL_PATH)
    article_vect = safe_load(ARTICLE_VECT_PATH)

    def predict_text(text: str, input_type: str):
        text = normalize_text(text)
        input_type = (input_type or "article").lower().strip()
        if input_type not in ("claim", "article"):
            input_type = "article"

        def fallback():
            t = text.lower()
            sensational = ["shocking", "breaking", "guarantee", "miracle", "100%", "exposed", "secret", "cure"]
            if len(text) < 40:
                return ("Uncertain", 0.55, 0.25, 0.20, 0.55, "fallback")
            if any(k in t for k in sensational):
                return ("Fake", 0.65, 0.15, 0.65, 0.20, "fallback")
            return ("Real", 0.62, 0.62, 0.18, 0.20, "fallback")

        if input_type == "claim":
            model, vect = claim_model, claim_vect
            model_name = "claim_model"
        else:
            model, vect = article_model, article_vect
            model_name = "article_model"

        if model is None or vect is None:
            return fallback()

        try:
            X = vect.transform([text])

            if hasattr(model, "predict_proba"):
                proba = model.predict_proba(X)[0]
                classes = list(getattr(model, "classes_", []))
                class_map = {str(c).lower(): i for i, c in enumerate(classes)}

                real_i = class_map.get("real")
                fake_i = class_map.get("fake")
                unc_i = class_map.get("uncertain", class_map.get("unknown"))

                if real_i is not None and fake_i is not None and len(classes) == 2:
                    real_p = float(proba[real_i])
                    fake_p = float(proba[fake_i])
                    conf = max(real_p, fake_p)
                    unc_p = max(0.0, 1.0 - conf)
                    label = "Real" if real_p >= fake_p else "Fake"
                    return (label, conf, real_p, fake_p, unc_p, model_name)

                if real_i is not None and fake_i is not None and unc_i is not None:
                    real_p = float(proba[real_i])
                    fake_p = float(proba[fake_i])
                    unc_p = float(proba[unc_i])
                    best = max([(real_p, "Real"), (fake_p, "Fake"), (unc_p, "Uncertain")], key=lambda x: x[0])
                    return (best[1], float(best[0]), real_p, fake_p, unc_p, model_name)

                best_i = int(max(range(len(proba)), key=lambda i: proba[i]))
                label_raw = str(classes[best_i]) if classes else "Uncertain"
                label = "Uncertain"
                if "real" in label_raw.lower():
                    label = "Real"
                elif "fake" in label_raw.lower():
                    label = "Fake"

                conf = float(proba[best_i])
                real_p = float(proba[real_i]) if real_i is not None else 0.0
                fake_p = float(proba[fake_i]) if fake_i is not None else 0.0
                unc_p = max(0.0, 1.0 - (real_p + fake_p))
                return (label, conf, real_p, fake_p, unc_p, model_name)

            pred = model.predict(X)[0]
            label_raw = str(pred).lower()
            if "real" in label_raw:
                return ("Real", 0.60, 0.60, 0.20, 0.20, model_name)
            if "fake" in label_raw:
                return ("Fake", 0.60, 0.20, 0.60, 0.20, model_name)
            return ("Uncertain", 0.55, 0.25, 0.20, 0.55, model_name)

        except Exception:
            return fallback()

    # ---------------- Routes ----------------
    @app.route("/")
    def index():
        return render_template("index.html", user=current_user())

    @app.route("/about")
    def about():
        return render_template("about.html", user=current_user())

    @app.route("/learn")
    def learn():
        return render_template("learn.html", user=current_user())

    # backward compatibility
    @app.route("/learn_more")
    def learn_more():
        return redirect(url_for("learn"))

    @app.route("/feed", methods=["GET", "POST"])
    def feed():
        return redirect(url_for("learn"))

    # ✅ REGISTER STEP-1: name + email + phone (no password here)
    @app.route("/register", methods=["GET", "POST"])
    def register():
        if request.method == "POST":
            name = (request.form.get("name") or "").strip()
            email = (request.form.get("email") or "").strip().lower()
            phone = normalize_phone(request.form.get("phone") or "")

            if not name or not email or not phone:
                flash("All fields are required (Name, Email, Phone).", "danger")
                return redirect(url_for("register"))

            if not valid_email(email):
                flash("Please enter a valid email address.", "danger")
                return redirect(url_for("register"))

            if len(phone) < 10:
                flash("Please enter a valid phone number (10 digits).", "danger")
                return redirect(url_for("register"))

            # email exists?
            conn = db_connect()
            existing = conn.execute("SELECT id FROM users WHERE email=?", (email,)).fetchone()
            conn.close()
            if existing:
                flash("Email already registered. Please login.", "warning")
                return redirect(url_for("login"))

            # store step1 in session then go password page
            session["reg_name"] = name
            session["reg_email"] = email
            session["reg_phone"] = phone
            return redirect(url_for("register_password"))

        return render_template("register.html", user=current_user())

    # ✅ REGISTER STEP-2: password + confirm
    @app.route("/register/password", methods=["GET", "POST"])
    def register_password():
        if not session.get("reg_email"):
            flash("Please fill registration details first.", "warning")
            return redirect(url_for("register"))

        if request.method == "POST":
            password = request.form.get("password") or ""
            confirm = request.form.get("confirm_password") or ""

            if len(password) < 6:
                flash("Password must be at least 6 characters.", "danger")
                return redirect(url_for("register_password"))

            if password != confirm:
                flash("Password and Confirm Password do not match.", "danger")
                return redirect(url_for("register_password"))

            name = session.get("reg_name")
            email = session.get("reg_email")
            phone = session.get("reg_phone")

            conn = db_connect()
            try:
                conn.execute("""
                    INSERT INTO users(name,email,phone,password_hash,created_at)
                    VALUES(?,?,?,?,?)
                """, (
                    name, email, phone,
                    generate_password_hash(password),
                    datetime.now().strftime("%Y-%m-%d %H:%M")
                ))
                conn.commit()
            except sqlite3.IntegrityError:
                conn.close()
                flash("Email already registered. Please login.", "warning")
                return redirect(url_for("login"))
            conn.close()

            session.pop("reg_name", None)
            session.pop("reg_email", None)
            session.pop("reg_phone", None)

            flash("Registration successful. Please login.", "success")
            return redirect(url_for("login"))

        return render_template("register_password.html", user=current_user(), reg_email=session.get("reg_email"))

    # ✅ LOGIN: remember me + show password supported from template
    @app.route("/login", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            email = (request.form.get("email") or "").strip().lower()
            password = request.form.get("password") or ""
            remember = request.form.get("remember") == "on"

            conn = db_connect()
            user = conn.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
            conn.close()

            if not user or not check_password_hash(user["password_hash"], password):
                flash("Invalid email or password.", "danger")
                return redirect(url_for("login"))

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]

            # ✅ Remember Me (make session persistent)
            session.permanent = bool(remember)
            if session.permanent:
                app.permanent_session_lifetime = timedelta(days=15)

            flash("Login successful.", "success")
            return redirect(url_for("dashboard"))

        return render_template("login.html", user=current_user())

    @app.route("/logout")
    def logout():
        session.clear()
        flash("Logged out successfully.", "info")
        return redirect(url_for("index"))

    @app.route("/dashboard")
    @login_required
    def dashboard():
        user = current_user()
        conn = db_connect()

        preds = conn.execute("""
            SELECT * FROM predictions
            WHERE user_id=?
            ORDER BY id DESC
            LIMIT 25
        """, (user["id"],)).fetchall()

        total = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=?", (user["id"],)).fetchone()["c"]
        real = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Real'", (user["id"],)).fetchone()["c"]
        fake = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Fake'", (user["id"],)).fetchone()["c"]
        uncertain = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Uncertain'", (user["id"],)).fetchone()["c"]
        conn.close()

        stats = {"total": total, "real": real, "fake": fake, "uncertain": uncertain}

        return render_template(
            "dashboard.html",
            user=user,
            predictions=preds,
            stats=stats
        )

    # ✅ Pie / Label stats
    @app.route("/api/dashboard_stats")
    @login_required
    def api_dashboard_stats():
        user = current_user()
        conn = db_connect()
        real = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Real'", (user["id"],)).fetchone()["c"]
        fake = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Fake'", (user["id"],)).fetchone()["c"]
        uncertain = conn.execute("SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND label='Uncertain'", (user["id"],)).fetchone()["c"]
        conn.close()
        return jsonify({"Real": real, "Fake": fake, "Uncertain": uncertain})

    # ✅ Histogram: claim vs article
    @app.route("/api/dashboard_types")
    @login_required
    def api_dashboard_types():
        user = current_user()
        conn = db_connect()
        claim = conn.execute(
            "SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND lower(input_type)='claim'",
            (user["id"],)
        ).fetchone()["c"]
        article = conn.execute(
            "SELECT COUNT(*) AS c FROM predictions WHERE user_id=? AND (lower(input_type)='article' OR input_type IS NULL OR input_type='')",
            (user["id"],)
        ).fetchone()["c"]
        conn.close()
        return jsonify({"Claim": claim, "Article": article})

    @app.route("/detect", methods=["GET", "POST"])
    @login_required
    def detect():
        user = current_user()

        if request.method == "POST":
            input_text = normalize_text(request.form.get("text") or "")
            input_type = (request.form.get("input_type") or "article").lower().strip()
            if input_type not in ("claim", "article"):
                input_type = "article"

            if len(input_text) < 20:
                flash("Please enter at least 20 characters.", "warning")
                return redirect(url_for("detect"))

            label, conf, real_p, fake_p, unc_p, model_used = predict_text(input_text, input_type)

            conn = db_connect()
            cur = conn.cursor()
            cur.execute("""
                INSERT INTO predictions(
                    user_id,input_text,input_type,label,confidence,
                    real_pct,fake_pct,uncertain_pct,model_used,created_at
                ) VALUES(?,?,?,?,?,?,?,?,?,?)
            """, (
                user["id"],
                input_text,
                input_type,
                label,
                float(conf),
                float(real_p),
                float(fake_p),
                float(unc_p),
                model_used,
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ))
            conn.commit()
            pred_id = cur.lastrowid
            conn.close()

            return redirect(url_for("result", pred_id=pred_id))

        return render_template("detect.html", user=user)

    @app.route("/result/<int:pred_id>")
    @login_required
    def result(pred_id):
        user = current_user()
        conn = db_connect()
        pred = conn.execute(
            "SELECT * FROM predictions WHERE id=? AND user_id=?",
            (pred_id, user["id"])
        ).fetchone()
        conn.close()

        if not pred:
            abort(404)

        result_label = pred["label"]
        confidence = float(pred["confidence"])

        real_pct = float(pred["real_pct"] or 0.0)
        fake_pct = float(pred["fake_pct"] or 0.0)
        uncertain_pct = float(pred["uncertain_pct"] or 0.0)

        if (real_pct + fake_pct + uncertain_pct) <= 0.0001:
            if result_label == "Real":
                real_pct, fake_pct, uncertain_pct = confidence, 1 - confidence, 0.0
            elif result_label == "Fake":
                real_pct, fake_pct, uncertain_pct = 1 - confidence, confidence, 0.0
            else:
                real_pct, fake_pct, uncertain_pct = 0.25, 0.20, 0.55

        result_obj = {
            "label": result_label,
            "confidence": confidence,
            "real_pct": real_pct,
            "fake_pct": fake_pct,
            "uncertain_pct": uncertain_pct,
            "model_used": pred["model_used"] if "model_used" in pred.keys() else ""
        }

        return render_template(
            "result.html",
            user=user,
            pred=pred,
            result_label=result_label,
            confidence=confidence,
            real_pct=real_pct,
            fake_pct=fake_pct,
            uncertain_pct=uncertain_pct,
            result=result_obj
        )

    @app.route("/history/<int:pred_id>")
    @login_required
    def history_item(pred_id):
        return redirect(url_for("result", pred_id=pred_id))

    @app.route("/feedback", methods=["GET", "POST"])
    @login_required
    def feedback():
        user = current_user()

        if request.method == "POST":
            pred_id = request.form.get("pred_id")
            rating = (request.form.get("rating") or "").strip()
            comments = (request.form.get("comments") or "").strip()

            conn = db_connect()
            conn.execute("""
                INSERT INTO feedback(user_id,pred_id,rating,comments,created_at)
                VALUES(?,?,?,?,?)
            """, (
                user["id"],
                int(pred_id) if pred_id and str(pred_id).isdigit() else None,
                rating,
                comments,
                datetime.now().strftime("%Y-%m-%d %H:%M")
            ))
            conn.commit()
            conn.close()

            flash("Thanks! Feedback saved.", "success")
            return redirect(url_for("dashboard"))

        return render_template("feed.html", user=user)

    # ---------------- Error Pages ----------------
    @app.errorhandler(404)
    def page_not_found(e):
        return render_template("errors/404.html", user=current_user()), 404

    @app.errorhandler(500)
    def internal_error(e):
        return render_template("errors/500.html", user=current_user()), 500

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)