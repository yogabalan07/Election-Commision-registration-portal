import os
import sqlite3
import tempfile
from flask import Blueprint, request, jsonify, send_file
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from middleware.role_middleware import role_required
from utils.database import get_connection, log_action

export_bp = Blueprint("export", __name__)


@export_bp.get("/booth/<booth_number>")
@jwt_required()
@role_required("admin")
def export_booth(booth_number):
    src = get_connection()
    cur = src.cursor()
    cur.execute("""SELECT id, full_name, aadhaar, phone, age, gender, address, constituency,
                          booth_number, face_encoding, face_image
                   FROM voters WHERE booth_number=? AND status='approved'""", (booth_number,))
    rows = cur.fetchall()
    src.close()

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".db")
    tmp.close()
    out = sqlite3.connect(tmp.name)
    out.execute("""CREATE TABLE voters (
        id INTEGER PRIMARY KEY,
        full_name TEXT, aadhaar TEXT, phone TEXT,
        age INTEGER, gender TEXT, address TEXT,
        constituency TEXT, booth_number TEXT,
        face_encoding BLOB, face_image BLOB
    )""")
    out.executemany("INSERT INTO voters VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    [tuple(r) for r in rows])
    out.commit()
    out.close()

    log_action(get_jwt_identity(), get_jwt().get("username"), "export_booth",
               "voters", None, request.remote_addr, f"booth={booth_number} count={len(rows)}")
    return send_file(tmp.name, as_attachment=True,
                     download_name=f"booth_{booth_number}.db",
                     mimetype="application/x-sqlite3")
