# engine.py
from knowledge_base import RULES

THRESHOLD = 0.2


def combine(cf1, cf2):
    """Gabungan dua CF untuk hipotesis yang sama."""
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    if cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    pembagi = 1 - min(abs(cf1), abs(cf2))
    return (cf1 + cf2) / pembagi


def premise_cf(rule, wm):
    """AND memakai min, OR memakai max."""
    nilai = [wm.get(e, 0.0) for e in rule["if"]]
    if rule["op"] == "AND":
        return min(nilai)
    return max(nilai)


def forward_chaining(facts):
    wm = dict(facts)          # working memory
    hasil = {}                # CF tiap hipotesis
    jejak = []                # untuk fasilitas HOW
    fired = set()
    berubah = True
    while berubah:
        berubah = False
        for rule in RULES:
            if rule["id"] in fired:
                continue
            cf_p = premise_cf(rule, {**wm, **hasil})
            if cf_p <= THRESHOLD:
                continue
            cf_r = cf_p * rule["cf"]
            h = rule["then"]
            if h in hasil:
                hasil[h] = combine(hasil[h], cf_r)
            else:
                hasil[h] = cf_r
            jejak.append((rule["id"], cf_p, cf_r, h,
                          hasil[h]))
            fired.add(rule["id"])
            berubah = True
    return hasil, jejak


def backward_chaining(goal, facts):
    if goal in facts:
        return facts[goal]
    total = None
    for rule in RULES:
        if rule["then"] != goal:
            continue
        nilai = [backward_chaining(e, facts)
                 for e in rule["if"]]
        if rule["op"] == "AND":
            cf_p = min(nilai)
        else:
            cf_p = max(nilai)
        if cf_p <= THRESHOLD:
            continue
        cf_r = cf_p * rule["cf"]
        if total is None:
            total = cf_r
        else:
            total = combine(total, cf_r)
    return total if total is not None else 0.0
