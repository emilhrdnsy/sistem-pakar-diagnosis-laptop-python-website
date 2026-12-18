# Sistem Pakar Diagnosis Laptop Mati

Contoh aplikasi web sistem pakar untuk **Buku Ajar Sistem Pakar** karya Emil Hardiansyah, S.Kom., M.Kom. (Bab VII Implementasi Sistem Pakar).

Aplikasi ini mendiagnosis penyebab laptop yang tidak mau menyala dengan:

- **knowledge base** berisi aturan IF–THEN dan nilai *certainty factor* (CF) dari pakar, disimpan di `data/knowledge_base.json`;
- **inference engine** *forward chaining* dan *backward chaining* dengan perhitungan CF (Bab III dan Bab IV);
- **fasilitas penjelasan** WHY (mengapa sebuah pertanyaan diajukan) dan HOW (jejak aturan yang menghasilkan kesimpulan).

> Hasil diagnosis adalah perkiraan untuk pembelajaran, bukan pengganti pemeriksaan teknisi.

## Struktur folder

```
sistem-pakar-diagnosis-laptop/
├── app.py                     # aplikasi web (Flask): rute dan halaman
├── requirements.txt           # daftar paket yang dibutuhkan
├── data/
│   └── knowledge_base.json    # gejala, kerusakan, dan aturan
├── sistem_pakar/
│   ├── engine.py              # inference engine + certainty factor
│   └── knowledge_base.py      # pembaca file JSON
├── templates/                 # tampilan halaman (HTML + Jinja)
├── static/style.css           # gaya tampilan
├── tests/                     # pengujian unit
└── konsol/                    # versi konsol (Listing 7.1–7.4 di buku)
```

## Cara menjalankan

1. Pasang **Python 3.9 atau lebih baru** dari <https://www.python.org>. Pada Windows, centang **Add Python to PATH** saat instalasi.
2. Unduh repositori ini (tombol **Code › Download ZIP** di GitHub, lalu ekstrak), atau:
   ```
   git clone https://github.com/USERNAME/sistem-pakar-diagnosis-laptop.git
   cd sistem-pakar-diagnosis-laptop
   ```
3. (Disarankan) Buat lingkungan virtual:
   ```
   python -m venv .venv
   ```
   lalu aktifkan: Windows `.venv\Scripts\activate`, macOS/Linux `source .venv/bin/activate`.
4. Pasang Flask:
   ```
   pip install -r requirements.txt
   ```
5. Jalankan aplikasi:
   ```
   python app.py
   ```
6. Buka browser ke **http://127.0.0.1:5000**. Hentikan server dengan **Ctrl+C**.

Di macOS/Linux, jika perintah `python` tidak dikenal, gunakan `python3` dan `pip3`.

## Menjalankan pengujian

```
python -m unittest discover -v
```

Pengujian memastikan hasil program sama dengan perhitungan manual di Bab IV (kerusakan motherboard 0,56; adaptor rusak 0,40; baterai rusak 0,32).

## Versi konsol

Program pada Listing 7.1–7.4 di buku ada di folder `konsol/` dan tidak membutuhkan Flask:

```
cd konsol
python main.py
python -m unittest -v test_engine
```

## Mengubah knowledge base

Buka `data/knowledge_base.json`. Untuk menambah aturan, tambahkan satu objek ke daftar `aturan`, misalnya:

```json
{"id": "R6", "if": ["E5"], "op": "AND", "then": "H2", "cf": 0.5}
```

- `if`: daftar kode gejala (premis);
- `op`: `"AND"` (semua premis, memakai nilai minimum) atau `"OR"` (salah satu, memakai nilai maksimum);
- `then`: kode kerusakan;
- `cf`: *certainty factor* aturan dari pakar, antara -1 dan 1.

Simpan file, lalu muat ulang halaman. Kode program tidak perlu diubah. Jangan lupa menjalankan ulang pengujian.

## Lisensi

MIT. Lihat file `LICENSE`.
