mhs@srv-akademik-250660121045:~/proyek-siakad$ cat api/app.py
from flask import Flask, jsonify, request
import sqlite3, datetime, socket, os

app = Flask(__name__)
DB_PATH = os.environ.get("DB_PATH", "/data/siakad.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS presensi (id INTEGER PRIMARY KEY AUTOINCREMENT, nim TEXT, waktu TEXT)"
    )
    conn.commit()
    conn.close()

@app.route("/api/")
def index():
    init_db()
    conn = sqlite3.connect(DB_PATH)
    total = conn.execute("SELECT COUNT(*) FROM presensi").fetchone()[0]
    conn.close()
    return jsonify({
        "layanan": "mini-siakad (Kelas A)",
        "host": socket.gethostname(),
        "total_presensi": total,
        "status": "ok"
    })

@app.route("/api/presensi", methods=["POST"])
def catat_presensi():
    init_db()
    data = request.get_json(silent=True) or {}
    nim = str(data.get("nim", "")).strip()
    if not nim:
        return jsonify({"error": "NIM wajib diisi"}), 400
    waktu = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    conn = sqlite3.connect(DB_PATH)
    conn.execute("INSERT INTO presensi (nim, waktu) VALUES (?, ?)", (nim, waktu))
    conn.commit()
    conn.close()
    return jsonify({"status": "tersimpan", "nim": nim, "waktu": waktu}), 201
mhs@srv-akademik-250660121045:~/proyek-siakad$
