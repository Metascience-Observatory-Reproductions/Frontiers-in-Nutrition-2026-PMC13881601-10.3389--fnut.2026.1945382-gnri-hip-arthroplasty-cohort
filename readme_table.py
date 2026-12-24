"""Print the README's published-vs-generated table (HTML) from compare.csv."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
COLS = [("Age", 1), ("Female", 0), ("BMI", 1), ("GNRI", 1), ("Albumin", 2), ("Hemoglobin", 2),
        ("CCI", 1), ("Operative_Time_min", 1), ("Blood_Loss_mL", 0), ("Mobilization_Days", 1)]
rows = list(csv.DictReader(open(HERE / "compare.csv", newline="")))
pick = []
for g in ["NNF", "MNF", "SNF"]:
    idx = [i for i, r in enumerate(rows) if r["Group"] == g]
    clipped = [i for i in idx if float(rows[i]["Blood_Loss_mL_published"]) == 50
               or float(rows[i]["Operative_Time_min_published"]) == 20]
    pick += [idx[0], idx[1]] + clipped[:1] + [idx[-1]]
print("<table>")
print("<tr><th rowspan=2>sheet row</th><th rowspan=2>Group</th>"
      + "".join(f"<th colspan=2>{c}</th>" for c, _ in COLS) + "</tr>")
print("<tr>" + "<th>pub.</th><th>gen.</th>" * len(COLS) + "</tr>")
for i in pick:
    r = rows[i]
    cells = []
    for c, d in COLS:
        g = float(r[f"{c}_generated"])
        p = float(r[f"{c}_published"])
        cells.append(f"<td>{p:.{d}f}</td><td>{g:.{d}f}</td>")
    print(f"<tr><td>{r['sheet_row']}</td><td>{r['Group']}</td>" + "".join(cells) + "</tr>")
print("</table>")
