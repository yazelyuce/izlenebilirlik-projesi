import os
from dotenv import load_dotenv
import pyodbc
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS

# --------------------------
# .env yükle
# --------------------------
load_dotenv()
DB_CONN = os.getenv("DB_CONN")

def get_conn():
    """Yeni bir pyodbc bağlantısı açar. Kullanım sonrası conn.close() edilmeli."""
    return pyodbc.connect(DB_CONN, autocommit=False)

def rows_to_dicts(cursor):
    """pyodbc cursor -> liste(dict) çevirir"""
    cols = [column[0] for column in cursor.description]
    return [dict(zip(cols, row)) for row in cursor.fetchall()]

# --------------------------
# Flask Uygulaması
# --------------------------
app = Flask(__name__, template_folder="templates")
CORS(app)

# --------------------------
# 2. GÜN: Test Endpoint
# --------------------------
@app.route("/api/test-conn", methods=["GET"])
def test_conn():
    """Basit bağlantı testi: EtGiris tablosundaki satır sayısını döndürür."""
    try:
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM EtGiris")
        count = cur.fetchone()[0]
        cur.close()
        conn.close()
        return jsonify({"status": "ok", "etgiris_count": count})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)}), 500

# --------------------------
# 3. GÜN: CRUD Endpointleri
# --------------------------

# EtGiris POST - yeni hayvan girişi
@app.route("/api/etgiris", methods=["POST"])
def add_etgiris():
    data = request.get_json()
    hayvan = data.get("hayvan_kodu")
    tedarikci = data.get("tedarikci")
    tarih = data.get("giris_tarihi")
    parti = data.get("parti_no")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO EtGiris (hayvan_kodu, tedarikci, giris_tarihi, parti_no) VALUES (?, ?, ?, ?)",
        (hayvan, tedarikci, tarih, parti)
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"status": "ok", "message": "EtGiris kaydı eklendi."})

# EtGiris GET - kayıtları listeleme
@app.route("/api/etgiris", methods=["GET"])
def list_etgiris():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, hayvan_kodu, tedarikci, giris_tarihi, parti_no FROM EtGiris ORDER BY giris_tarihi DESC")
    data = rows_to_dicts(cur)
    cur.close()
    conn.close()
    return jsonify(data)

# Uretim POST - yeni üretim kaydı
@app.route("/api/uretim", methods=["POST"])
def add_uretim():
    data = request.get_json()
    urun = data.get("urun_adi")
    parti_no = data.get("urun_parti_no")
    hayvan_parti = data.get("kullanilan_hayvan_parti_no")
    tarih = data.get("uretim_tarihi")
    skt = data.get("skt")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO Uretim (urun_adi, urun_parti_no, kullanilan_hayvan_parti_no, uretim_tarihi, skt) VALUES (?, ?, ?, ?, ?)",
        (urun, parti_no, hayvan_parti, tarih, skt)
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"status": "ok", "message": "Uretim kaydı eklendi."})

# Sevkiyat POST - yeni sevkiyat kaydı
@app.route("/api/sevkiyat", methods=["POST"])
def add_sevkiyat():
    data = request.get_json()
    parti_no = data.get("urun_parti_no")
    bayi = data.get("bayi")
    tarih = data.get("cikis_tarihi")
    miktar = data.get("miktar")

    conn = get_conn()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO Sevkiyat (urun_parti_no, bayi, cikis_tarihi, miktar) VALUES (?, ?, ?, ?)",
        (parti_no, bayi, tarih, miktar)
    )
    conn.commit()
    cur.close()
    conn.close()
    return jsonify({"status": "ok", "message": "Sevkiyat kaydı eklendi."})

# --------------------------
# Ana Sayfa (Opsiyonel)
# --------------------------
@app.route("/")
def index():
    return render_template("index.html")  # templates/index.html mevcutsa yükler

# --------------------------
# Main
# --------------------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
