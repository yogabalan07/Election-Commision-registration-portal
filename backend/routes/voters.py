from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from middleware.role_middleware import role_required
from utils.database import db_cursor, log_action
from utils.validators import is_valid_aadhaar, is_valid_phone, is_valid_age
from utils.face_utils import decode_base64_image, generate_encoding

voters_bp = Blueprint("voters", __name__)


@voters_bp.post("/")
@jwt_required()
@role_required("registrar", "admin")
def create_voter():
    data = request.get_json() or {}
    required = ["full_name", "aadhaar", "age", "gender", "constituency", "booth_number"]
    for f in required:
        if not data.get(f):
            return jsonify({"error": f"{f} is required"}), 400
    if not is_valid_aadhaar(data["aadhaar"]):
        return jsonify({"error": "Invalid Aadhaar"}), 400
    if data.get("phone") and not is_valid_phone(data["phone"]):
        return jsonify({"error": "Invalid phone"}), 400
    if not is_valid_age(data["age"]):
        return jsonify({"error": "Age must be >= 18"}), 400

    encoding_blob = None
    image_blob = None
    if data.get("face_image"):
        try:
            img_bytes = decode_base64_image(data["face_image"])
            encoding_blob, image_blob = generate_encoding(img_bytes)
        except Exception as e:
            return jsonify({"error": f"face processing failed: {e}"}), 400

    uid = get_jwt_identity()
    with db_cursor() as cur:
        cur.execute(
            """INSERT INTO voters
               (full_name, aadhaar, phone, email, age, gender, address, constituency,
                booth_number, face_encoding, face_image, status, registered_by)
               VALUES (?,?,?,?,?,?,?,?,?,?,?, 'pending', ?)""",
            (
                data["full_name"], data["aadhaar"], data.get("phone"), data.get("email"),
                int(data["age"]), data["gender"], data.get("address"), data["constituency"],
                data["booth_number"], encoding_blob, image_blob, uid,
            ),
        )
        new_id = cur.lastrowid

    log_action(uid, get_jwt().get("username"), "create_voter",
               "voters", new_id, request.remote_addr, data["aadhaar"])
    return jsonify({"id": new_id, "status": "pending"}), 201


@voters_bp.get("/")
@jwt_required()
def list_voters():
    status = request.args.get("status")
    booth = request.args.get("booth")
    q = "SELECT id, full_name, aadhaar, phone, age, gender, constituency, booth_number, status, created_at FROM voters WHERE 1=1"
    params = []
    if status:
        q += " AND status=?"
        params.append(status)
    if booth:
        q += " AND booth_number=?"
        params.append(booth)
    q += " ORDER BY created_at DESC LIMIT 500"
    with db_cursor() as cur:
        cur.execute(q, params)
        rows = [dict(r) for r in cur.fetchall()]
    return jsonify(rows)


@voters_bp.get("/<int:voter_id>")
@jwt_required()
def get_voter(voter_id):
    with db_cursor() as cur:
        cur.execute("SELECT * FROM voters WHERE id=?", (voter_id,))
        v = cur.fetchone()
    if not v:
        return jsonify({"error": "not found"}), 404
    d = dict(v)
    d.pop("face_encoding", None)
    if d.get("face_image"):
        import base64
        d["face_image"] = "data:image/jpeg;base64," + base64.b64encode(d["face_image"]).decode()
    return jsonify(d)


@voters_bp.put("/<int:voter_id>")
@jwt_required()
@role_required("registrar", "admin")
def update_voter(voter_id):
    data = request.get_json() or {}
    fields = ["full_name", "phone", "email", "age", "gender", "address", "constituency", "booth_number"]
    sets = [f"{f}=?" for f in fields if f in data]
    vals = [data[f] for f in fields if f in data]
    if not sets:
        return jsonify({"error": "no fields"}), 400
    vals.append(voter_id)
    with db_cursor() as cur:
        cur.execute(f"UPDATE voters SET {', '.join(sets)}, updated_at=CURRENT_TIMESTAMP WHERE id=? AND status='pending'", vals)
    log_action(get_jwt_identity(), get_jwt().get("username"), "update_voter",
               "voters", voter_id, request.remote_addr)
    return jsonify({"message": "updated"})


@voters_bp.delete("/<int:voter_id>")
@jwt_required()
@role_required("admin")
def delete_voter(voter_id):
    with db_cursor() as cur:
        cur.execute("DELETE FROM voters WHERE id=?", (voter_id,))
    log_action(get_jwt_identity(), get_jwt().get("username"), "delete_voter",
               "voters", voter_id, request.remote_addr)
    return jsonify({"message": "deleted"})
