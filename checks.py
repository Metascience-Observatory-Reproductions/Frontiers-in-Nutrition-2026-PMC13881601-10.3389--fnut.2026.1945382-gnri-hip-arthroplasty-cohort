"""Consistency checks on Supplementary Table 1 that need no generator, plus the searches
behind the "Not explained" section. Prints numbered observations."""

import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "supplementary_table_1.csv", newline="")))
GROUPS = ["NNF", "MNF", "SNF"]


def col(name, g=None):
    return np.array([float(r[name]) for r in rows if g is None or r["Group"] == g])


# Printed in the article (Tables 1, 2, 7): mean, SD per group, and the overall p-value.
PRINTED_CONT = {
    "Age": ([(75.34, 6.53), (76.79, 7.06), (80.79, 8.43)], "<0.001"),
    "BMI": ([(25.06, 3.95), (23.27, 3.69), (21.81, 3.91)], "<0.001"),
    "GNRI": ([(97.35, 4.64), (88.14, 3.67), (76.72, 4.03)], "<0.001"),
    "Albumin": ([(3.87, 0.41), (3.36, 0.52), (2.94, 0.61)], "<0.001"),
    "Hemoglobin": ([(11.40, 1.62), (10.84, 1.75), (10.09, 1.67)], "<0.001"),
    "CCI": ([(3.06, 1.41), (3.77, 1.67), (4.77, 1.58)], "<0.001"),
    "Operative_Time_min": ([(83.63, 20.54), (85.14, 24.48), (89.42, 28.03)], "0.028"),
    "Blood_Loss_mL": ([(317.71, 119.32), (354.89, 145.44), (419.63, 164.33)], "<0.001"),
    "Mobilization_Days": ([(2.41, 1.06), (3.07, 1.34), (4.20, 1.75)], "<0.001"),
    "CRP_mg_L": ([(12.84, 6.56), (18.59, 8.39), (25.81, 11.21)], "<0.001"),
    "NLR": ([(4.22, 1.84), (5.40, 2.15), (7.07, 2.65)], "<0.001"),
    "Serum_Creatinine_mg_dL": ([(1.02, 0.29), (1.12, 0.31), (1.28, 0.41)], "<0.001"),
}
# Generator constants (replay.py) for the reproduced continuous columns.
GEN_CONST = {
    "Age": [(75.2, 6.8), (77.1, 7.4), (80.4, 8.1)], "BMI": [(24.6, 4.1), (23.2, 3.8), (21.5, 3.4)],
    "GNRI": [(96.9, 4.6), (88.3, 3.7), (76.8, 4.2)], "Albumin": [(3.86, 0.42), (3.41, 0.51), (2.88, 0.58)],
    "Hemoglobin": [(11.4, 1.6), (10.8, 1.7), (10.1, 1.8)], "CCI": [(3.1, 1.4), (3.8, 1.6), (4.6, 1.7)],
    "Operative_Time_min": [(82, 21), (86, 24), (91, 27)], "Blood_Loss_mL": [(310, 120), (350, 140), (410, 160)],
    "Mobilization_Days": [(2.3, 1.1), (3.1, 1.4), (4.2, 1.8)],
}
# Printed counts (Tables 1-5, 7) and overall p-values.
PRINTED_BIN = {
    "Female": ((261, 198, 120), "0.042"), "ASA_III_or_more": ((235, 196, 120), "0.021"),
    "Diabetes": ((76, 70, 48), "0.051"), "CKD_stage3plus": ((49, 62, 56), "<0.001"),
    "Cognitive_impairment": ((72, 75, 68), "<0.001"), "Preop_wait_gt48h": ((94, 114, 80), "<0.001"),
    "THA": ((186, 152, 77), "0.941"), "Cemented_Implant": ((247, 217, 113), "0.505"),
    "Transfusion": ((70, 88, 66), "<0.001"), "ICU_Admission": ((36, 33, 36), "<0.001"),
    "Any_Complication": ((80, 102, 80), "<0.001"), "SSI": ((14, 24, 20), "<0.001"),
    "Pneumonia": ((24, 36, 30), "<0.001"), "Delirium": ((37, 52, 46), "<0.001"),
    "DVT_PE": ((8, 15, 14), "0.003"), "AKI": ((16, 23, 22), "<0.001"),
    "Reoperation": ((6, 9, 9), "0.037"), "Readmission_30d": ((25, 37, 31), "<0.001"),
    "Independent_Ambulation": ((266, 165, 52), "<0.001"), "Walker_Dependent": ((111, 130, 83), "<0.001"),
    "Bed_Bound": ((21, 37, 35), "<0.001"), "Discharge_Home": ((233, 140, 43), "<0.001"),
    "Discharge_Rehab": ((132, 148, 91), "<0.001"), "Long_Term_Care": ((33, 44, 36), "<0.001"),
    "Mortality_30d": ((11, 20, 18), "<0.001"), "Mortality_90d": ((21, 38, 32), "<0.001"),
    "Mortality_6m": ((32, 52, 43), "<0.001"), "Mortality_1y": ((53, 79, 62), "<0.001"),
    "Vitamin_D_Deficiency": ((176, 185, 116), "<0.001"),
}


def fmt_p(p):
    return "<0.001" if p < 0.001 else f"{p:.3f}"


k = 0


def obs(text):
    global k
    k += 1
    print(f"\n{k}. {text}")


obs("Group sizes in the sheet: " + ", ".join(f"{g} {len(col('Age', g))}" for g in GROUPS)
    + " (Methods: NNF n = 398, MNF n = 332, SNF n = 170).")

obs("Continuous variables: mean ± SD of the sheet (sample SD) against the printed tables.")
n_eq = n_tot = 0
for name, (printed, p_print) in PRINTED_CONT.items():
    parts = []
    for g, (pm, ps) in zip(GROUPS, printed):
        x = col(name, g)
        m, s = x.mean(), x.std(ddof=1)
        eq = f"{m:.2f}" == f"{pm:.2f}" and f"{s:.2f}" == f"{ps:.2f}"
        n_eq += eq
        n_tot += 1
        parts.append(f"{g} {m:.2f} ± {s:.2f} (printed {pm:.2f} ± {ps:.2f}{'' if eq else ' DIFFERS'})")
    p = stats.f_oneway(*[col(name, g) for g in GROUPS]).pvalue
    print(f"   {name}: " + "; ".join(parts) + f"; ANOVA p {fmt_p(p)} (printed {p_print})")
print(f"   {n_eq} of {n_tot} group means and SDs equal the printed values to 2 decimals.")

obs("Binary variables: counts in the sheet against the printed tables, and Pearson chi-square p.")
n_eq = n_tot = 0
n_peq = 0
for name, (printed, p_print) in PRINTED_BIN.items():
    counts = [int(col(name, g).sum()) for g in GROUPS]
    ns = [len(col(name, g)) for g in GROUPS]
    eq = tuple(counts) == printed
    n_eq += eq
    n_tot += 1
    table = np.array([counts, [n - c for n, c in zip(ns, counts)]])
    p = stats.chi2_contingency(table, correction=False)[1]
    n_peq += fmt_p(p) == p_print
    print(f"   {name}: {counts} (printed {list(printed)}{'' if eq else ' DIFFERS'}); "
          f"chi-square p {fmt_p(p)} (printed {p_print})")
print(f"   {n_eq} of {n_tot} rows of counts equal the printed counts; "
      f"{n_peq} of {n_tot} chi-square p-values equal the printed p-values.")

obs("The generator's constants are round numbers near, but not equal to, the printed table values "
    "(the printed values are the sheet's own sample mean and SD).")
for name, consts in GEN_CONST.items():
    print(f"   {name}: " + "; ".join(
        f"{g} normal({a}, {b}) vs printed {pm:.2f} ± {ps:.2f}"
        for g, (a, b), (pm, ps) in zip(GROUPS, consts, PRINTED_CONT[name][0])))

obs("GNRI against the formula in the Methods: GNRI = 1.489 x albumin (g/L) + 41.7 x (weight/ideal "
    "weight), weight ratio capped at 1.0. Albumin is given in g/dL, so the largest GNRI a row's "
    "albumin allows is 14.89 x albumin + 41.7.")
gnri, alb = col("GNRI"), col("Albumin")
cap = 14.89 * alb + 41.7
over = gnri > cap + 0.05
print(f"   rows with GNRI above that maximum: {over.sum()} of {len(gnri)}; "
      + ", ".join(f"{g} {int(over[[r['Group'] == g for r in rows]].sum())}" for g in GROUPS))
print(f"   largest excess: {np.max(gnri - cap):.1f} points; correlation of GNRI with albumin "
      f"within groups: " + ", ".join(
          f"{g} {np.corrcoef(col('GNRI', g), col('Albumin', g))[0, 1]:.3f}" for g in GROUPS))
print("   GNRI range per group: " + ", ".join(
    f"{g} {col('GNRI', g).min():.1f}-{col('GNRI', g).max():.1f}" for g in GROUPS))

obs("Values held at a lower bound (the sheet's minimum, repeated): "
    + "; ".join(
        f"{name} = {lo}: " + ", ".join(f"{g} {int((col(name, g) == lo).sum())}" for g in GROUPS)
        for name, lo in [("Operative_Time_min", 20), ("Blood_Loss_mL", 50), ("Mobilization_Days", 0.5),
                         ("CRP_mg_L", 0.1), ("NLR", 0.1)]))

comp = ["SSI", "Pneumonia", "Delirium", "DVT_PE", "AKI", "Reoperation"]
anyc = col("Any_Complication")
some = np.sum([col(c) for c in comp], axis=0) > 0
obs(f"'Any_Complication' (the 'recorded composite') against its components {comp}: "
    f"{int(((anyc == 1) & ~some).sum())} rows have Any_Complication = 1 with no component event; "
    f"{int(((anyc == 0) & some).sum())} rows have a component event with Any_Complication = 0.")

m = [col(c) for c in ["Mortality_30d", "Mortality_90d", "Mortality_6m", "Mortality_1y"]]
nested = all((a <= b).all() for a, b in zip(m, m[1:]))
obs(f"Mortality indicators are nested (30 d <= 90 d <= 6 m <= 1 y) in every row: {nested}.")

fun = col("Independent_Ambulation") + col("Walker_Dependent") + col("Bed_Bound")
dis = col("Discharge_Home") + col("Discharge_Rehab") + col("Long_Term_Care")
obs(f"Table 4 footnote ('overlapping positive indicators were recorded in 218 and 226 patients'): "
    f"rows with 2 or more positive functional indicators {int((fun >= 2).sum())}, discharge "
    f"indicators {int((dis >= 2).sum())}; rows with none: {int((fun == 0).sum())} and {int((dis == 0).sum())}.")

# --- searches behind "Not explained" ---------------------------------------------------------
UNREPRO_BIN = ["Any_Complication", "SSI", "Pneumonia", "Delirium", "DVT_PE", "AKI", "Reoperation",
               "Readmission_30d", "Independent_Ambulation", "Walker_Dependent", "Bed_Bound",
               "Discharge_Home", "Discharge_Rehab", "Long_Term_Care", "Mortality_30d", "Mortality_90d",
               "Mortality_6m", "Mortality_1y", "Vitamin_D_Deficiency"]
N_DOUBLES = 60000


def threshold_hits(u, y):
    """Offsets k where u[k:k+n] separates y: all ones below all zeros, or all ones above."""
    n = len(y)
    hits = []
    for start in range(0, len(u) - n + 1, 4000):
        stop = min(start + 4000, len(u) - n + 1)
        idx = np.arange(start, stop)[:, None] + np.arange(n)[None, :]
        w = u[idx]
        a, b = w[:, y], w[:, ~y]
        ok = (a.max(1) < b.min(1)) | (a.min(1) > b.max(1))
        hits += [int(v) for v in np.arange(start, stop)[ok]]
    return hits


obs(f"Search for the outcome indicators in seed 42: every window of the first {N_DOUBLES:,} doubles "
    "of RandomState(42) (as binomial(1, p) or rand() < p would use them, at the double-aligned "
    "start and after one 32-bit word), group by group, tested for a single threshold that "
    "separates 1s from 0s.")
streams = {}
rs = np.random.RandomState(42)
streams["aligned"] = rs.random_sample(N_DOUBLES)
rs = np.random.RandomState(42)
rs.randint(0, 2)
streams["one word"] = rs.random_sample(N_DOUBLES)
for g in GROUPS:
    for name in ["THA", "Female"]:
        y = col(name, g).astype(bool)
        print(f"   positive control {g} {name}: hits at {threshold_hits(streams['aligned'], y)}")
found = 0
for label, u in streams.items():
    for g in GROUPS:
        for name in UNREPRO_BIN:
            y = col(name, g).astype(bool)
            h = threshold_hits(u, y)
            found += len(h)
            if h:
                print(f"   {label} {g} {name}: hits {h[:5]}")
print(f"   hits for the {len(UNREPRO_BIN)} outcome columns x 3 groups x 2 alignments: {found}")

obs("CRP, NLR and creatinine fitted as normal draws (least-squares mean and SD) at the three "
    "places in seed 42 they could follow: a fresh RandomState(42), the end of part 1, the end of "
    "part 2. Share of cells within 0.75 of the last printed digit:")
sizes = {g: len(col("Age", g)) for g in GROUPS}


def state_after(part):
    """RandomState(42) advanced past part 1 or part 2 of replay.py (same calls, same order)."""
    import replay
    rs = np.random.RandomState(42)
    steps = replay.BASELINE if part == 1 else replay.PERIOPERATIVE
    for g in GROUPS:
        for name, kind, const in steps:
            if kind == "binomial":
                rs.binomial(1, const[g], sizes[g])
            else:
                rs.normal(const[g][0], const[g][1], sizes[g])
    return rs


for label, rs in [("fresh seed 42", np.random.RandomState(42)), ("after part 1", state_after(1)),
                  ("after part 2", state_after(2))]:
    shares = []
    for g in GROUPS:
        for name in ["CRP_mg_L", "NLR", "Serum_Creatinine_mg_dL"]:
            y = col(name, g)
            z = rs.standard_normal(len(y))
            A = np.c_[np.ones_like(z), z]
            c, *_ = np.linalg.lstsq(A, y, rcond=None)
            shares.append(np.mean(np.abs(y - A @ c) < 0.0075))
        rs.random_sample(len(y))   # Vitamin_D_Deficiency
    print(f"   {label}: " + ", ".join(f"{s:.3f}" for s in shares))
print("   (the rngdetect screen of these three columns, per group, is saved under screen/)")
