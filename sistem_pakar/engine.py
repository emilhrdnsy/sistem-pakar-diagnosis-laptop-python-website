"""Inference engine: forward/backward chaining dengan certainty factor."""

SKALA_JAWABAN = [
    (0.0, "Tidak tahu"),
    (0.2, "Sedikit yakin"),
    (0.4, "Mungkin"),
    (0.6, "Cukup yakin"),
    (0.8, "Yakin"),
    (1.0, "Sangat yakin"),
]


def combine(cf1, cf2):
    """Gabungan dua CF untuk hipotesis yang sama (Tabel 4.3)."""
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))


def premise_cf(rule, wm):
    """CF premis: min untuk AND, max untuk OR."""
    nilai = [wm.get(e, 0.0) for e in rule["if"]]
    return min(nilai) if rule["op"] == "AND" else max(nilai)


def forward_chaining(facts, rules, threshold=0.2):
    """Mengembalikan (hasil, jejak). hasil: {hipotesis: CF}."""
    wm = dict(facts)
    hasil, jejak, fired = {}, [], set()
    berubah = True
    while berubah:
        berubah = False
        for rule in rules:
            if rule["id"] in fired:
                continue
            cf_p = premise_cf(rule, {**wm, **hasil})
            if cf_p <= threshold:
                continue
            cf_r = cf_p * rule["cf"]
            h = rule["then"]
            hasil[h] = cf_r if h not in hasil else combine(hasil[h], cf_r)
            jejak.append({"aturan": rule["id"], "cf_premis": cf_p,
                          "cf_aturan": rule["cf"], "cf_hasil": cf_r,
                          "hipotesis": h, "akumulasi": hasil[h]})
            fired.add(rule["id"])
            berubah = True
    return hasil, jejak


def backward_chaining(goal, facts, rules, threshold=0.2):
    """CF sebuah tujuan, dihitung dari aturan-aturan yang menyimpulkannya."""
    if goal in facts:
        return facts[goal]
    total = None
    for rule in rules:
        if rule["then"] != goal:
            continue
        nilai = [backward_chaining(e, facts, rules, threshold) for e in rule["if"]]
        cf_p = min(nilai) if rule["op"] == "AND" else max(nilai)
        if cf_p <= threshold:
            continue
        cf_r = cf_p * rule["cf"]
        total = cf_r if total is None else combine(total, cf_r)
    return total if total is not None else 0.0


def istilah(cf):
    """Menerjemahkan CF ke istilah sehari-hari (Tabel 4.2)."""
    besar = abs(cf)
    if besar <= 0.2:
        return "Tidak tahu"
    if besar < 0.5:
        kata = "Mungkin"
    elif besar < 0.7:
        kata = "Kemungkinan besar"
    elif besar < 0.9:
        kata = "Hampir pasti"
    else:
        kata = "Pasti"
    return kata if cf > 0 else kata + " tidak"


def alasan_pertanyaan(kode_gejala, rules, label):
    """Fasilitas WHY: aturan yang memakai gejala ini."""
    hasil = []
    for r in rules:
        if kode_gejala in r["if"]:
            premis = f" {r['op']} ".join(r["if"])
            hasil.append(f"{r['id']}: IF {premis} THEN {label[r['then']]} (CF {r['cf']})")
    return hasil
