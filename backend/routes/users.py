from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from middleware.role_middleware import role_required
from utils.database import db_cursor, log_action
from utils.security import hash_password

users_bp = Blueprint("users", __name__)


@users_bp.get("/")
@jwt_required()
@role_required("admin")
def list_users():
    with db_cursor() as cur:
        cur.execute("SELECT id, username, role, full_name, email, active, created_at FROM users")
        rows = [dict(r) for r in cur.fetchall()]
    return jsonify(rows)


@users_bp.post("/")
@jwt_required()
@role_required("admin")
def create_user():
    data = request.get_json() or {}
    for f in ("username", "password", "role"):
        if not data.get(f):
            return jsonify({"error": f"{f} required"}), 400
    if data["role"] not in ("admin", "registrar", "approver"):
        return jsonify({"error": "invalid role"}), 400
    with db_cursor() as cur:
        cur.execute("""INSERT INTO users (username, password_hash, role, full_name, email)
                       VALUES (?,?,?,?,?)""",
                    (data["username"], hash_password(data["password"]),
                     data["role"], data.get("full_name"), data.get("email")))
        new_id = cur.lastrowid
    log_action(get_jwt_identity(), get_jwt().get("username"), "create_user",
               "users", new_id, request.remote_addr, data["username"])
    return jsonify({"id": new_id}), 201


@users_bp.delete("/<int:user_id>")
@jwt_required()
@role_required("admin")
def deactivate_user(user_id):
    with db_cursor() as cur:
        cur.execute("UPDATE users SET active=0 WHERE id=?", (user_id,))
    log_action(get_jwt_identity(), get_jwt().get("username"), "deactivate_user",
               "users", user_id, request.remote_addr)
    return jsonify({"message": "deactivated"})
