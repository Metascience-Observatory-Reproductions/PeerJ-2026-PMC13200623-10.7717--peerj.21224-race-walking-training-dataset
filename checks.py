"""Consistency checks on the published values that need no random-number generator.
Everything is recomputed from the transcribed CSV (and, if sources/ holds the two
spreadsheets and openpyxl is installed, the CSV is first compared with the spreadsheets).

S1 = peerj-14-21224-s001.xlsx ("Anonymized Longitudinal Dataset ...", 21 columns per sheet)
S2 = peerj-14-21224-s002.xlsx ("Processed Dataset for Time-Series Regression Analysis ...",
     22 columns per sheet, including Sport_Result in seconds)
Sheets are the years 2021..2024; each sheet has 30 rows (Athlete_1.. / A01..).
"""
import csv
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
CSV_IN = next(HERE.glob("*race-walking-training-dataset.csv"))
S1, S2 = "peerj-14-21224-s001.xlsx", "peerj-14-21224-s002.xlsx"
YEARS = ["2021", "2022", "2023", "2024"]

D, ORDER, CELLS = {}, {}, {}
for r in csv.DictReader(open(CSV_IN, encoding="utf-8")):
    D.setdefault((r["file"], r["sheet"], r["column"]), []).append(float(r["published"]))
    ORDER.setdefault(r["file"], [])
    if r["column"] not in ORDER[r["file"]]:
        ORDER[r["file"]].append(r["column"])
    CELLS[(r["file"], r["sheet"], r["cell"])] = float(r["published"])


def col(f, y, c):
    return np.array(D[(f, y, c)])


def pooled(f, c):
    return np.concatenate([col(f, y, c) for y in YEARS])


def section(t):
    print(f"\n== {t}")


# 0. transcription against the spreadsheets, when they are present -----------------------------
section("0. CSV against the spreadsheets in sources/ (skipped if absent)")
try:
    import openpyxl
    from openpyxl.utils import get_column_letter
    src = HERE / "sources"
    if (src / S1).exists() and (src / S2).exists():
        n = bad = 0
        for f in (S1, S2):
            wb = openpyxl.load_workbook(src / f, data_only=True)
            for ws in wb:
                for row in ws.iter_rows(min_row=2):
                    for c in row[1:]:
                        n += 1
                        bad += CELLS[(f, ws.title, c.coordinate)] != float(c.value)
        print(f"{n} spreadsheet cells compared with the CSV, {bad} differ")
    else:
        print("sources/ has no spreadsheets; skipped")
except ImportError:
    print("openpyxl not installed; skipped")

# 1. shape ---------------------------------------------------------------------------------------
section("1. Shape")
for f in (S1, S2):
    print(f"{f}: {len(ORDER[f])} columns x {len(YEARS)} sheets x 30 rows = "
          f"{len(ORDER[f]) * len(YEARS) * 30} cells")

# 2. paper's Table 1: Kruskal-Wallis p-values across the four years -----------------------------
section("2. Table 1 Kruskal-Wallis p-values vs the same test on the spreadsheet values (4 years x 30 athletes)")
T1 = [  # paper variable, paper KW p, column in S1, column in S2
    ("Fat (%)", 0.0002, "Fat (%)", "Fat_pct"), ("Step Length (m)", 0.0004, "Step Length (m)", "Step_Length"),
    ("Speed (m/s)", 0.0005, "Speed (m/s)", "Speed"), ("RER", 0.0006, "RER", "RER"),
    ("Sport Result", 0.0007, None, "Sport_Result"), ("VO2max (ml/kg/min)", 0.0008, "VO2max (ml/kg/min)", "VO2max"),
    ("MM (Watt)", 0.0009, "MM Power (Watt)", "MM_Watt"), ("1RM (kg)", 0.0010, "1RM (kg)", "1RM"),
    ("BF (kg)", 0.0012, "BF (kg)", "BF"), ("HR (bpm)", 0.0015, "HR (bpm)", "HR"),
    ("V'O2 (l/min)", 0.0017, "VO2 (l/min)", "VO2"), ("V'O2/HR (ml)", 0.0019, "VO2/HR (ml)", "VO2_HR"),
    ("BM (kg)", 0.0021, "BM (kg)", "BM")]
print(f"{'variable':22s} {'paper p':>8s} {'S1 p':>8s} {'S2 p':>8s}")
n_sig1 = n_sig2 = 0
for name, pp, c1, c2 in T1:
    p1 = stats.kruskal(*[col(S1, y, c1) for y in YEARS]).pvalue if c1 else float("nan")
    p2 = stats.kruskal(*[col(S2, y, c2) for y in YEARS]).pvalue
    n_sig1 += p1 < 0.05
    n_sig2 += p2 < 0.05
    print(f"{name:22s} {pp:8.4f} {p1:8.3f} {p2:8.3f}")
print(f"variables with p < 0.05: {n_sig1} of 12 in S1, {n_sig2} of 13 in S2 (the paper lists all 13 as 'Yes')")

# 3. Results text: variability statistics --------------------------------------------------------
section("3. Variability statistics quoted in the Results text")
print('Paper: "SD = 85.03 W in both cases" (MM, 2022 and 2024); "V = 23.32%" lactate 2021; "V ≈ 30.79%" fat mass 2022-2024')
for f, mm, la, bf in ((S1, "MM Power (Watt)", "LT (LA mmol/l)", "BF (kg)"), (S2, "MM_Watt", "LA", "BF")):
    for y in YEARS:
        out = []
        for lab, c in (("MM sd", mm), ("LA cv%", la), ("BF cv%", bf)):
            x = col(f, y, c)
            v = x.std(ddof=1) if lab == "MM sd" else 100 * x.std(ddof=1) / x.mean()
            out.append(f"{lab} {v:6.2f}")
        print(f"{f[-9:-5]} {y}: " + "; ".join(out) + "   (n-1 denominator; n denominator gives about 1.7% smaller values)")

# 4. R0 correlations and the regression with Sport_Result (S2) ----------------------------------
section("4. Correlation of each predictor with Sport_Result in S2 (paper: R0 > 0.70 for LA, VO2max, HR, 1RM; R0 = 0.69 for MM Watt)")
sr = pooled(S2, "Sport_Result")
preds = [c for c in ORDER[S2] if c != "Sport_Result"]
r0 = {c: np.corrcoef(pooled(S2, c), sr)[0, 1] for c in preds}
print("pooled over 4 years (n = 120): " + ", ".join(f"{c} {v:+.2f}" for c, v in r0.items()))
print(f"largest |r| = {max(abs(v) for v in r0.values()):.2f}; LA {r0['LA']:+.2f}, VO2max {r0['VO2max']:+.2f}, "
      f"HR {r0['HR']:+.2f}, 1RM {r0['1RM']:+.2f}, MM_Watt {r0['MM_Watt']:+.2f}")
for y in YEARS:
    ry = {c: np.corrcoef(col(S2, y, c), col(S2, y, "Sport_Result"))[0, 1] for c in preds}
    print(f"  {y} only (n = 30): largest |r| = {max(abs(v) for v in ry.values()):.2f}")


def r2(cols):
    X = np.column_stack([np.ones(len(sr))] + [pooled(S2, c) for c in cols])
    beta = np.linalg.lstsq(X, sr, rcond=None)[0]
    res = sr - X @ beta
    return 1 - res.var() / sr.var()


print(f"multiple linear regression R2 of Sport_Result on HR, VE, Step_Length (paper: R2 = 0.61): {r2(['HR', 'VE', 'Step_Length']):.3f}")
six = ["HR", "Step_Length", "VE", "VCO2", "VO2max", "1RM"]
print(f"  on HR, Step_Length, VE, VCO2, VO2max, 1RM: {r2(six):.3f}; on all 21 predictors: {r2(preds):.3f} (in-sample, n = 120)")

# 5. same athletes, two spreadsheets ------------------------------------------------------------
section("5. The two spreadsheets describe the same 30 athletes and years; do their values agree row by row?")
pairs = [("BH (cm)", "BH", 0.01), ("BM (kg)", "BM", 1), ("BMI (kg/m²)", "BMI", 1), ("FFM (kg)", "FFM", 1),
         ("VO2max (ml/kg/min)", "VO2max", 1), ("HR (bpm)", "HR", 1), ("1RM (kg)", "1RM", 1)]
print("rows paired by position (Athlete_k with A0k, same year); BH converted cm -> m")
for c1, c2, k in pairs:
    a, b = pooled(S1, c1) * k, pooled(S2, c2)
    print(f"  {c1:20s} r = {np.corrcoef(a, b)[0, 1]:+.2f}; mean abs difference {np.abs(a - b).mean():.3g}")
print("same-named columns, means over all 120 values (S1 vs S2): " + "; ".join(
    f"{c1} {pooled(S1, c1).mean():.4g} vs {pooled(S2, c2).mean():.4g}"
    for c1, c2 in (("Cw", "Cw"), ("MM Power (Watt)", "MM_Watt"), ("RFD", "RFD"), ("Step Length (m)", "Step_Length"))))

# 6. a person's height does not change between seasons -----------------------------------------
section("6. Body height of the same athlete across the four seasons")
for f, c, unit in ((S1, "BH (cm)", "cm"), (S2, "BH", "m")):
    m = np.array([col(f, y, c) for y in YEARS])           # 4 years x 30 athletes
    within = m.std(axis=0, ddof=1).mean()
    overall = m.std(ddof=1)
    icc = stats.f_oneway(*m.T).statistic                    # F of between-athlete variation
    print(f"{f[-9:-5]}: mean within-athlete SD {within:.3g} {unit}; SD of all 120 values {overall:.3g} {unit}; "
          f"one-way ANOVA between athletes F = {icc:.2f} (p = {stats.f_oneway(*m.T).pvalue:.2f})")
    rng_within = (m.max(axis=0) - m.min(axis=0))
    print(f"      largest change in one athlete's height across seasons: {rng_within.max():.3g} {unit}; median {np.median(rng_within):.3g} {unit}")

# 7. identities between columns of the same row ----------------------------------------------
section("7. Relations that hold by definition between columns of the same row (S1; S2 similar)")


def cmp(label, f, calc, ref, tol):
    n = ok = 0
    for y in YEARS:
        c, r_ = calc(f, y), ref(f, y)
        n += len(c)
        ok += int((np.abs(c - r_) <= tol).sum())
    print(f"  {label:58s} {ok:3d} of {n} rows within {tol}")


c1 = lambda c: (lambda f, y: col(f, y, c))
cmp("BMI = BM / (BH/100)^2 (S1)", S1, lambda f, y: col(f, y, "BM (kg)") / (col(f, y, "BH (cm)") / 100) ** 2, c1("BMI (kg/m²)"), 0.1)
cmp("BMI = BM / BH^2 (S2)", S2, lambda f, y: col(f, y, "BM") / col(f, y, "BH") ** 2, c1("BMI"), 0.1)
cmp("BM = FFM + BF (S1), kg", S1, lambda f, y: col(f, y, "FFM (kg)") + col(f, y, "BF (kg)"), c1("BM (kg)"), 1.0)
cmp("BM = FFM + BF (S2), kg", S2, lambda f, y: col(f, y, "FFM") + col(f, y, "BF"), c1("BM"), 1.0)
cmp("Fat (%) = 100 BF / BM (S1), percentage points", S1, lambda f, y: 100 * col(f, y, "BF (kg)") / col(f, y, "BM (kg)"), c1("Fat (%)"), 1.0)
cmp("RER = VCO2 / VO2 (S1)", S1, lambda f, y: col(f, y, "VCO2 (l/min)") / col(f, y, "VO2 (l/min)"), c1("RER"), 0.02)
cmp("RER = VCO2 / VO2 (S2)", S2, lambda f, y: col(f, y, "VCO2") / col(f, y, "VO2"), c1("RER"), 0.02)
cmp("VO2/HR = 1000 VO2 / HR (S1), ml per beat", S1, lambda f, y: 1000 * col(f, y, "VO2 (l/min)") / col(f, y, "HR (bpm)"), c1("VO2/HR (ml)"), 0.5)
cmp("VO2 = VO2max x BM / 1000 (S1), l/min", S1, lambda f, y: col(f, y, "VO2max (ml/kg/min)") * col(f, y, "BM (kg)") / 1000, c1("VO2 (l/min)"), 0.1)
cmp("VO2 = VO2max x BM / 1000 (S2), l/min", S2, lambda f, y: col(f, y, "VO2max") * col(f, y, "BM") / 1000, c1("VO2"), 0.1)

# 8. correlation between columns -------------------------------------------------------------
section("8. Correlations between columns (pooled 120 rows)")
for f in (S1, S2):
    cs = ORDER[f]
    M = np.corrcoef(np.array([pooled(f, c) for c in cs]))
    np.fill_diagonal(M, 0)
    i, j = np.unravel_index(np.abs(M).argmax(), M.shape)
    print(f"{f[-9:-5]}: largest |r| between any two of the {len(cs)} columns = {abs(M[i, j]):.2f} ({cs[i]} vs {cs[j]}); "
          f"number of pairs with |r| > 0.80 (the paper's collinearity threshold): {int((np.abs(M[np.triu_indices(len(cs), 1)]) > 0.8).sum())}")
for f, a, b in ((S1, "BM (kg)", "BMI (kg/m²)"), (S1, "VO2 (l/min)", "VCO2 (l/min)"), (S1, "BM (kg)", "FFM (kg)"),
                (S2, "BM", "BMI"), (S2, "VO2", "VCO2"), (S2, "BM", "FFM")):
    print(f"  {f[-9:-5]} r({a}, {b}) = {np.corrcoef(pooled(f, a), pooled(f, b))[0, 1]:+.2f}")

# 9. Table 4 ----------------------------------------------------------------------------------
section("9. Table 4 'Actual (2024)' time 01:35:32 against the Sport_Result column of S2")
print("01:35:32 =", 1 * 3600 + 35 * 60 + 32, "s")
for y in YEARS:
    m = col(S2, y, "Sport_Result").mean()
    h, rem = divmod(round(m), 3600)
    print(f"  mean Sport_Result {y}: {m:.2f} s = {h:02d}:{rem // 60:02d}:{rem % 60:02d}")

# 10. the paper's analysis software is R; R's own stream is not the one that matches -----------
section("10. First three S1 'BH (cm)' values (2021): published, NumPy seed 42, R set.seed(42) + rnorm")
import shutil
import subprocess

np.random.seed(42)
print("published     :", [CELLS[(S1, "2021", f"B{i}")] for i in (2, 3, 4)])
print("numpy normal  :", [round(float(v), 2) for v in np.random.normal(167, 4, 3)])
if shutil.which("Rscript"):
    out = subprocess.run(["Rscript", "-e", "set.seed(42); cat(round(167 + 4 * rnorm(3), 2))"],
                         capture_output=True, text=True).stdout.strip()
    print("R rnorm       :", out)
else:
    print("R rnorm       : Rscript not available")
