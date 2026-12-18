"""Aplikasi web Sistem Pakar Diagnosis Laptop Mati."""
from flask import Flask, render_template, request

from sistem_pakar.engine import (SKALA_JAWABAN,
                                 alasan_pertanyaan,
                                 forward_chaining, istilah)
from sistem_pakar.knowledge_base import muat_knowledge_base

app = Flask(__name__)


@app.route("/")
def beranda():
    kb = muat_knowledge_base()
    return render_template("index.html", kb=kb)


@app.route("/konsultasi", methods=["GET"])
def konsultasi():
    kb = muat_knowledge_base()
    pertanyaan = []
    for g in kb["gejala"]:
        why = alasan_pertanyaan(g["kode"], kb["aturan"],
                                kb["label"])
        pertanyaan.append({**g, "why": why})
    return render_template("konsultasi.html", kb=kb,
                           pertanyaan=pertanyaan,
                           skala=SKALA_JAWABAN)


@app.route("/hasil", methods=["POST"])
def hasil():
    kb = muat_knowledge_base()
    # 1. Baca jawaban formulir menjadi fakta (CF 0..1)
    fakta = {}
    for g in kb["gejala"]:
        try:
            nilai = float(request.form.get(g["kode"], 0))
        except ValueError:
            nilai = 0.0
        fakta[g["kode"]] = min(max(nilai, 0.0), 1.0)

    # 2. Jalankan inference engine
    cf, jejak = forward_chaining(fakta, kb["aturan"],
                                 kb["ambang_batas"])

    # 3. Susun hasil untuk ditampilkan, CF terbesar dulu
    kerusakan = {k["kode"]: k for k in kb["kerusakan"]}
    diagnosis = []
    for h, nilai in sorted(cf.items(),
                           key=lambda x: -x[1]):
        persen = round(max(nilai, 0) * 100)
        diagnosis.append({**kerusakan[h], "cf": nilai,
                          "persen": persen,
                          "istilah": istilah(nilai)})

    teks_skala = dict(SKALA_JAWABAN)
    jawaban = []
    for g in kb["gejala"]:
        v = fakta[g["kode"]]
        teks = teks_skala.get(v, v)
        jawaban.append({"pertanyaan": g["pertanyaan"],
                        "cf": v, "teks": teks})
    return render_template("hasil.html", kb=kb,
                           diagnosis=diagnosis,
                           jejak=jejak, jawaban=jawaban)


@app.route("/basis-pengetahuan")
def basis_pengetahuan():
    kb = muat_knowledge_base()
    return render_template("basis.html", kb=kb)


if __name__ == "__main__":
    # app.run(debug=True)
    # Masalah HTTP ERROR 403 (Access to 127.0.0.1 was denied) pada macOS ini terjadi karena port 5000 yang digunakan oleh Flask bentrok dengan layanan bawaan macOS bernama AirPlay Receiver (yang juga berjalan di port 5000), atau karena aplikasi Flask Anda belum memiliki rute (@app.route('/')) yang mengizinkan akses ke halaman utama.
    app.run(debug=True, port=5001)
