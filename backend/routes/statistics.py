from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required
from utils.database import db_cursor

stats_bp = Blueprint("stats", __name__)


@stats_bp.get("/dashboard")
@jwt_required()
def dashboard():
    with db_cursor() as cur:
        cur.execute("SELECT COUNT(*) AS c FROM voters")
        total = cur.fetchone()["c"]
        cur.execute("SELECT COUNT(*) AS c FROM voters WHERE status='pending'")
        pending = cur.fetchone()["c"]
        cur.execute("SELECT COUNT(*) AS c FROM voters WHERE status='approved'")
        approved = cur.fetchone()["c"]
        cur.execute("SELECT COUNT(*) AS c FROM voters WHERE status='rejected'")
        rejected = cur.fetchone()["c"]
        cur.execute("""SELECT booth_number, COUNT(*) AS c FROM voters
                       WHERE status='approved' GROUP BY booth_number""")
        booths = [dict(r) for r in cur.fetchall()]
        cur.execute("""SELECT DATE(created_at) AS day, COUNT(*) AS c
                       FROM voters GROUP BY DATE(created_at)
                       ORDER BY day DESC LIMIT 14""")
        daily = [dict(r) for r in cur.fetchall()]
    return jsonify({
        "total": total, "pending": pending, "approved": approved, "rejected": rejected,
        "by_booth": booths, "daily": daily,
    })


@stats_bp.get("/audit")
@jwt_required()
def audit():
    with db_cursor() as cur:
        cur.execute("SELECT * FROM audit_logs ORDER BY timestamp DESC LIMIT 200")
        rows = [dict(r) for r in cur.fetchall()]
    return jsonify(rows)
