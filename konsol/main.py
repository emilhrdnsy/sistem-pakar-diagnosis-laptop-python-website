# main.py
from knowledge_base import LABEL
from engine import forward_chaining, backward_chaining

SKALA = {"0": 0.0, "1": 0.2, "2": 0.4,
         "3": 0.6, "4": 0.8, "5": 1.0}


def tanya(kode):
    print(f"Apakah {LABEL[kode]}?")
    print("  0=tidak tahu 1=sedikit yakin 2=mungkin")
    print("  3=cukup yakin 4=yakin 5=sangat yakin")
    return SKALA[input("  Jawaban: ").strip()]


def tampilkan(hasil, jejak):
    print("\nHasil diagnosis:")
    urut = sorted(hasil.items(), key=lambda x: -x[1])
    for h, cf in urut:
        print(f"  {LABEL[h]:<22} CF = {cf:.2f}")
    print("\nPenjelasan (HOW):")
    for rid, cf_p, cf_r, h, akhir in jejak:
        print(f"  {rid}: premis {cf_p:.2f} -> {h} "
              f"{cf_r:+.2f} (total {akhir:+.2f})")


if __name__ == "__main__":
    gejala = ["E1", "E2", "E3", "E4", "E5"]
    fakta = {e: tanya(e) for e in gejala}
    hasil, jejak = forward_chaining(fakta)
    tampilkan(hasil, jejak)
