from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from middleware.role_middleware import role_required
from utils.database import db_cursor, log_action

approval_bp = Blueprint("approval", __name__)


@approval_bp.get("/pending")
@jwt_required()
@role_required("approver", "admin")
def pending():
    with db_cursor() as cur:
        cur.execute("""SELECT id, full_name, aadhaar, age, gender, constituency, booth_number, created_at
                       FROM voters WHERE status='pending' ORDER BY created_at ASC""")
        rows = [dict(r) for r in cur.fetchall()]
    return jsonify(rows)


@approval_bp.post("/<int:voter_id>/approve")
@jwt_required()
@role_required("approver", "admin")
def approve(voter_id):
    uid = get_jwt_identity()
    with db_cursor() as cur:
        cur.execute("""UPDATE voters SET status='approved', approved_by=?, updated_at=CURRENT_TIMESTAMP
                       WHERE id=? AND status='pending'""", (uid, voter_id))
    log_action(uid, get_jwt().get("username"), "approve_voter",
               "voters", voter_id, request.remote_addr)
    return jsonify({"message": "approved"})


@approval_bp.post("/<int:voter_id>/reject")
@jwt_required()
@role_required("approver", "admin")
def reject(voter_id):
    reason = (request.get_json() or {}).get("reason", "")
    uid = get_jwt_identity()
    with db_cursor() as cur:
        cur.execute("""UPDATE voters SET status='rejected', approved_by=?, rejection_reason=?,
                       updated_at=CURRENT_TIMESTAMP WHERE id=? AND status='pending'""",
                    (uid, reason, voter_id))
    log_action(uid, get_jwt().get("username"), "reject_voter",
               "voters", voter_id, request.remote_addr, reason)
    return jsonify({"message": "rejected"})
