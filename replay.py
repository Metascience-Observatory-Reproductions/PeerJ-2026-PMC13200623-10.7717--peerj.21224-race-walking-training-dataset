"""Regenerate the values of the two supplementary spreadsheets of
"Artificial neural network predictive models for optimizing the training process in race
walking" (PeerJ 2026, doi 10.7717/peerj.21224) with NumPy only.

One program: seed NumPy's legacy generator once with 42, then, for each spreadsheet (S1, S2),
each sheet (2021..2024) and each column from left to right, draw 30 values (one per athlete)
with np.random.normal(mean, sd, 30). The draws are consecutive, so the whole program uses
stream positions 0..5159 (S1: 4 sheets x 21 columns x 30; S2: 4 sheets x 22 columns x 30).

Writes compare.csv (published, generated = exact generator output, diff) and exits non-zero
unless every published cell equals the generated value rounded to the printed precision
(2 decimals in S1, 3 in S2).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CSV_IN = next(HERE.glob("*race-walking-training-dataset.csv"))
N_ATHLETES = 30
YEARS = ["2021", "2022", "2023", "2024"]

# (column name in the spreadsheet, mean, sd) in the order the columns appear in the sheet
S1 = [("BH (cm)", 167, 4), ("BM (kg)", 57, 5), ("BMI (kg/m²)", 20.5, 1.5), ("FFM (kg)", 44, 4),
      ("MM (kg)", 23, 2.5), ("BF (kg)", 13, 3), ("Fat (%)", 18, 3), ("VO2max (ml/kg/min)", 58, 4),
      ("VO2 (l/min)", 3.2, 0.3), ("VCO2 (l/min)", 3.1, 0.3), ("V_E (l/min)", 110, 10),
      ("HR (bpm)", 174, 6), ("VO2/HR (ml)", 18.2, 2), ("RER", 0.96, 0.05),
      ("LT (LA mmol/l)", 4, 0.6), ("Cw", 0.95, 0.08), ("Step Length (m)", 1.08, 0.05),
      ("Speed (m/s)", 3.3, 0.2), ("1RM (kg)", 130, 12), ("MM Power (Watt)", 630, 60),
      ("RFD", 14000, 1300)]
S2 = [("BH", 1.68, 0.05), ("BM", 56, 3), ("BMI", 19.8, 1.2), ("FFM", 44.5, 2.5),
      ("MM_kg", 25, 1.8), ("BF", 10.5, 2), ("Fat_pct", 18.5, 3), ("VO2max", 55, 4.5),
      ("VO2", 3, 0.3), ("VCO2", 2.8, 0.25), ("VE", 95, 10), ("HR", 172, 7),
      ("VO2_HR", 17.5, 1.5), ("RER", 0.92, 0.05), ("LA", 5.5, 1.2), ("Cw", 0.24, 0.02),
      ("Step_Length", 1.3, 0.08), ("Speed", 3.35, 0.12), ("1RM", 130, 12),
      ("MM_Watt", 480, 55), ("RFD", 2700, 300), ("Sport_Result", 5730, 150)]
SPECS = [("peerj-14-21224-s001.xlsx", S1, 2), ("peerj-14-21224-s002.xlsx", S2, 3)]

published = {}
for r in csv.DictReader(open(CSV_IN, encoding="utf-8")):
    published.setdefault((r["file"], r["sheet"], r["column"]), []).append(r)

np.random.seed(42)
pos = 0
rows, n_ok, n_all, worst = [], 0, 0, {}
for fname, spec, decimals in SPECS:
    for year in YEARS:
        for col, mean, sd in spec:
            gen = np.random.normal(mean, sd, N_ATHLETES)
            cells = published[(fname, year, col)]
            assert len(cells) == N_ATHLETES
            for i, (cell, g) in enumerate(zip(cells, gen)):
                g = float(g)
                p = float(cell["published"])
                d = p - g
                ok = round(g, decimals) == p
                n_all += 1
                n_ok += ok
                worst[fname] = max(worst.get(fname, 0.0), abs(d))
                rows.append([fname, year, cell["cell"], cell["athlete"], col, pos + i,
                             repr(p), repr(g), "0" if d == 0 else f"{d:.2e}"])
            pos += N_ATHLETES

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["file", "sheet", "cell", "athlete", "column", "stream_position",
                "published", "generated", "diff"])
    w.writerows(rows)

print(f"stream positions used: 0..{pos - 1}")
for fname, _, decimals in SPECS:
    print(f"{fname}: largest |published - generated| {worst[fname]:.2e} (half the printed step: {0.5 * 10 ** -decimals:.1e})")
print(f"{n_ok} of {n_all} published values reproduced (generated value rounded to the printed precision equals the published value).")
sys.exit(0 if n_ok == n_all else 1)
