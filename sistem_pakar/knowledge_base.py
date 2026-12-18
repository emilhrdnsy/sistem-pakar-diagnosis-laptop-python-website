"""Membaca knowledge base dari file JSON."""
import json
from pathlib import Path

LOKASI_DEFAULT = Path(__file__).resolve().parent.parent / "data" / "knowledge_base.json"


def muat_knowledge_base(lokasi=LOKASI_DEFAULT):
    """Mengembalikan isi knowledge base sebagai dictionary."""
    with open(lokasi, encoding="utf-8") as f:
        kb = json.load(f)
    kb["label"] = {g["kode"]: g["pertanyaan"] for g in kb["gejala"]}
    kb["label"].update({k["kode"]: k["nama"] for k in kb["kerusakan"]})
    return kb
