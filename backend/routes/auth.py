from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from utils.database import db_cursor, log_action
from utils.security import verify_password

auth_bp = Blueprint("auth", __name__)


@auth_bp.post("/login")
def login():
    data = request.get_json() or {}
    username = data.get("username", "").strip()
    password = data.get("password", "")
    if not username or not password:
        return jsonify({"error": "username and password required"}), 400

    with db_cursor() as cur:
        cur.execute("SELECT * FROM users WHERE username=? AND active=1", (username,))
        user = cur.fetchone()

    if not user or not verify_password(password, user["password_hash"]):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(
        identity=str(user["id"]),
        additional_claims={"role": user["role"], "username": user["username"]},
    )
    log_action(user["id"], user["username"], "login", ip=request.remote_addr)
    return jsonify({
        "access_token": token,
        "user": {
            "id": user["id"],
            "username": user["username"],
            "role": user["role"],
            "full_name": user["full_name"],
        },
    })


@auth_bp.post("/logout")
@jwt_required()
def logout():
    claims = get_jwt()
    log_action(get_jwt_identity(), claims.get("username"), "logout", ip=request.remote_addr)
    return jsonify({"message": "logged out"})


@auth_bp.get("/me")
@jwt_required()
def me():
    uid = get_jwt_identity()
    with db_cursor() as cur:
        cur.execute("SELECT id, username, role, full_name, email FROM users WHERE id=?", (uid,))
        u = cur.fetchone()
    if not u:
        return jsonify({"error": "not found"}), 404
    return jsonify(dict(u))
