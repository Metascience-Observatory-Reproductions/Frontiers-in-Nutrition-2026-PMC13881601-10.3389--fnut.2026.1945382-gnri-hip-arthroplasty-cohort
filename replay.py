"""Regenerate the baseline and perioperative columns of Supplementary Table 1
(Sun et al., Frontiers in Nutrition 2026) with NumPy's legacy RandomState, seed 42,
and compare every cell with supplementary_table_1.csv.

Writes compare.csv (one row per patient; for each of the 19 columns the published
value, the generator's exact output and the difference). Exits 1 on any mismatch.
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
GROUPS = ["NNF", "MNF", "SNF"]

# Each step: (column, kind, constants per group). Drawn in this order, group by group.
#   normal: (mean, sd, decimals, lower bound or None)   binomial: p
BASELINE = [
    ("Age", "normal", {"NNF": (75.2, 6.8, 1, None), "MNF": (77.1, 7.4, 1, None), "SNF": (80.4, 8.1, 1, None)}),
    ("Female", "binomial", {"NNF": 0.61, "MNF": 0.566, "SNF": 0.72}),
    ("BMI", "normal", {"NNF": (24.6, 4.1, 1, None), "MNF": (23.2, 3.8, 1, None), "SNF": (21.5, 3.4, 1, None)}),
    ("GNRI", "normal", {"NNF": (96.9, 4.6, 1, None), "MNF": (88.3, 3.7, 1, None), "SNF": (76.8, 4.2, 1, None)}),
    ("Albumin", "normal", {"NNF": (3.86, 0.42, 2, None), "MNF": (3.41, 0.51, 2, None), "SNF": (2.88, 0.58, 2, None)}),
    ("Hemoglobin", "normal", {"NNF": (11.4, 1.6, 2, None), "MNF": (10.8, 1.7, 2, None), "SNF": (10.1, 1.8, 2, None)}),
    ("ASA_III_or_more", "binomial", {"NNF": 0.61, "MNF": 0.563, "SNF": 0.72}),
    ("CCI", "normal", {"NNF": (3.1, 1.4, 1, None), "MNF": (3.8, 1.6, 1, None), "SNF": (4.6, 1.7, 1, None)}),
    ("Diabetes", "binomial", {"NNF": 0.21, "MNF": 0.27, "SNF": 0.32}),
    ("CKD_stage3plus", "binomial", {"NNF": 0.126, "MNF": 0.189, "SNF": 0.25}),
    ("Cognitive_impairment", "binomial", {"NNF": 0.173, "MNF": 0.25, "SNF": 0.38}),
    ("Preop_wait_gt48h", "binomial", {"NNF": 0.243, "MNF": 0.34, "SNF": 0.47}),
]
PERIOPERATIVE = [
    ("THA", "binomial", {"NNF": 0.461, "MNF": 0.44, "SNF": 0.414}),
    ("Cemented_Implant", "binomial", {"NNF": 0.612, "MNF": 0.645, "SNF": 0.68}),
    ("Operative_Time_min", "normal", {"NNF": (82, 21, 1, 20), "MNF": (86, 24, 1, 20), "SNF": (91, 27, 1, 20)}),
    ("Blood_Loss_mL", "normal", {"NNF": (310, 120, 0, 50), "MNF": (350, 140, 0, 50), "SNF": (410, 160, 0, 50)}),
    ("Mobilization_Days", "normal", {"NNF": (2.3, 1.1, 1, 0.5), "MNF": (3.1, 1.4, 1, 0.5), "SNF": (4.2, 1.8, 1, 0.5)}),
    ("Transfusion", "binomial", {"NNF": 0.18, "MNF": 0.27, "SNF": 0.40}),
    ("ICU_Admission", "binomial", {"NNF": 0.058, "MNF": 0.12, "SNF": 0.21}),
]


def load():
    with open(HERE / "supplementary_table_1.csv", newline="") as f:
        return list(csv.DictReader(f))


def generate(rows):
    """Return {column: list of (exact generated value, printed value, clipped?)} in sheet order."""
    sizes = {g: sum(r["Group"] == g for r in rows) for g in GROUPS}
    out = {}
    for steps in (BASELINE, PERIOPERATIVE):
        rng = np.random.RandomState(42)          # each part starts from seed 42
        for g in GROUPS:
            n = sizes[g]
            for col, kind, const in steps:
                if kind == "binomial":
                    x = rng.binomial(1, const[g], n)
                    cells = [(int(v), int(v), False) for v in x]
                else:
                    mean, sd, dec, lo = const[g]
                    raw = rng.normal(mean, sd, n)
                    held = raw if lo is None else np.clip(raw, lo, None)
                    printed = np.round(held, dec)
                    cells = [(float(h), float(p), bool(lo is not None and r < lo))
                             for r, h, p in zip(raw, held, printed)]
                out.setdefault(col, []).extend(cells)
    return out


def main():
    rows = load()
    gen = generate(rows)
    cols = [c for c, _, _ in BASELINE + PERIOPERATIVE]
    header = ["sheet_row", "Group"]
    for c in cols:
        header += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
    n_ok = n_all = n_clip = 0
    per_col = {}
    with open(HERE / "compare.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        for i, r in enumerate(rows):
            line = [r["sheet_row"], r["Group"]]
            for c in cols:
                pub = float(r[c])
                exact, printed, clipped = gen[c][i]
                ok = abs(pub - printed) < 1e-9
                n_all += 1
                n_ok += ok
                n_clip += clipped and ok
                per_col.setdefault(c, [0, 0])
                per_col[c][0] += ok
                per_col[c][1] += 1
                d = pub - exact
                line += [r[c], repr(exact), "0" if d == 0 else f"{d:.2e}"]
            w.writerow(line)
    for c in cols:
        print(f"{c:22s} {per_col[c][0]:4d} of {per_col[c][1]:4d}")
    print(f"cells held at a lower bound (published = bound, draw below it): {n_clip}")
    print(f"{n_ok} of {n_all} cells reproduced (19 columns x 900 patients, NumPy RandomState(42)).")
    return 0 if n_ok == n_all else 1


if __name__ == "__main__":
    sys.exit(main())
