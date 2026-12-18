# knowledge_base.py
RULES = [
    {"id": "R1", "if": ["E1"], "op": "AND",
     "then": "H1", "cf": 0.8},
    {"id": "R2", "if": ["E2", "E3"], "op": "AND",
     "then": "H3", "cf": 0.7},
    {"id": "R3", "if": ["E4", "E5"], "op": "OR",
     "then": "H2", "cf": 0.8},
    {"id": "R4", "if": ["E2"], "op": "AND",
     "then": "H1", "cf": 0.4},
    {"id": "R5", "if": ["E3"], "op": "AND",
     "then": "H1", "cf": -0.6},
]

LABEL = {
    "E1": "indikator charger tidak menyala",
    "E2": "laptop mati total",
    "E3": "tetap mati dengan adaptor lain",
    "E4": "hanya menyala saat adaptor terpasang",
    "E5": "baterai cepat habis",
    "H1": "adaptor rusak",
    "H2": "baterai rusak",
    "H3": "kerusakan motherboard",
}
