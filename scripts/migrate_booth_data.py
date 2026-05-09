"""Export approved voters of a booth to a portable SQLite file."""
import sqlite3, sys
booth = sys.argv[1] if len(sys.argv) > 1 else "001"
src = sqlite3.connect("backend/instance/master_database.db")
src.row_factory = sqlite3.Row
rows = src.execute("SELECT * FROM voters WHERE booth_number=? AND status='approved'", (booth,)).fetchall()
out = sqlite3.connect(f"booth_{booth}.db")
out.execute("""CREATE TABLE voters (id INTEGER PRIMARY KEY, full_name TEXT, aadhaar TEXT,
               phone TEXT, age INTEGER, gender TEXT, address TEXT, constituency TEXT,
               booth_number TEXT, face_encoding BLOB, face_image BLOB)""")
for r in rows:
    out.execute("INSERT INTO voters VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                (r["id"], r["full_name"], r["aadhaar"], r["phone"], r["age"],
                 r["gender"], r["address"], r["constituency"], r["booth_number"],
                 r["face_encoding"], r["face_image"]))
out.commit(); out.close()
print(f"Exported {len(rows)} voters to booth_{booth}.db")
