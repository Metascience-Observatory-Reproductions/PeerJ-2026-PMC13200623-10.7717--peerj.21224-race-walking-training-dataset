# Reproducing data in "Artificial neural network predictive models for optimizing the training process in race walking: a longitudinal observational study" with a random number generator

**Summary**

- All 5,160 numeric cells of the paper's two supplementary spreadsheets (S1: 2,520 cells, S2: 2,640 cells; 4 yearly sheets × 30 athletes × 21 or 22 columns) are reproduced, at the printed precision, by one NumPy program: `np.random.seed(42)`, then `np.random.normal(mean, sd, 30)` once per column, in sheet order, with round-number means and SDs (for example `167 + 4·z` for body height in S1). The draws are consecutive (stream positions 0–5159, no gaps).
- The paper presents these files as measured data: "Anonymized Longitudinal Dataset of Physiological, Biomechanical, and Strength Variables in Elite Female Race Walkers (2021–2024)". It does not say they were simulated.
- Columns that are linked by definition in real data (BMI, body mass and height; fat-free mass + fat mass = body mass; RER = VCO2/VO2) are unrelated here, and a person's height changes by up to 20 cm between seasons. The two spreadsheets disagree about the same athletes and years.
- Summary statistics in the paper (Table 1 Kruskal–Wallis p-values, SD and CV values in the Results text, R0 correlations > 0.70) do not follow from the spreadsheet values (`checks.py`).

## Paper

Dariusz Skalski, Magdalena Prończuk, Kinga Łosińska, Petr Stastny, Adam Maszczyk, Adam Zajac. "Artificial neural network predictive models for optimizing the training process in race walking: a longitudinal observational study". *PeerJ* 14 (2026), article e21224.
DOI: [10.7717/peerj.21224](https://doi.org/10.7717/peerj.21224) · Europe PMC: [PMC13200623](https://europepmc.org/article/PMC/PMC13200623)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The article has no data table of individual athletes. Two supplementary spreadsheets hold the individual values (transcribed in `PeerJ-2026-PMC13200623-10.7717--peerj.21224-race-walking-training-dataset.csv`):

- **S1** (`peerj-14-21224-s001.xlsx`): "Supplemental Information 1 Anonymized Longitudinal Dataset of Physiological, Biomechanical, and Strength Variables in Elite Female Race Walkers (2021–2024)". Sheets 2021–2024, rows Athlete_1–Athlete_30, 21 columns (BH (cm), BM (kg), …, RFD), printed to 2 decimals.
- **S2** (`peerj-14-21224-s002.xlsx`): "Supplemental Information 2 Processed Dataset for Time-Series Regression Analysis of Race Walking Performance". Same four sheets, rows A01–A30, 22 columns including `Sport_Result` (seconds), printed to 3 decimals.

What the paper says about them. Methods, "Participants and sampling strategy": "A cohort of 30 female athletes specializing in race walking were purposively selected". Methods, "Data collection and reproducibility": "Data were collected across a four-year longitudinal period (2021–2024), with assessments conducted seasonally (autumn, winter, spring, summer)". Data Availability: "The anonymized longitudinal dataset of elite female race walkers from 2021–2024; the processed time-series feature matrix and targets for regression models; and code are available in the Supplemental Files." The Sport Result is "obtained from certified competition records (Polish Athletics Association, PZLA)" (Methods, "Biomechanical analysis of walking technique"). "Statistical software and reproducibility" lists "Specification of random seeds for all stochastic procedures", with no seed for the datasets. The only sentences using "simulate" or "simulation" concern the treadmill incline ("a 1% incline to simulate outdoor walking conditions") and the 2025–2029 scenarios ("Adaptive scenario simulation"); the article has no "synthetic" or "hypothetical".

## Finding

```python
import numpy as np
np.random.seed(42)
for spreadsheet in (S1, S2):                  # S1 columns first: positions 0-2519, then S2: 2520-5159
    for sheet in ("2021", "2022", "2023", "2024"):
        for name, mean, sd in COLUMNS[spreadsheet]:        # columns left to right
            column = np.random.normal(mean, sd, 30)        # one value per athlete, row 2..31
            column = np.round(column, 2 if spreadsheet == S1 else 3)
```

The `(mean, sd)` pairs are in `replay.py`. A few of them: S1 height 167 ± 4 cm, body mass 57 ± 5 kg, HR 174 ± 6, 1RM 130 ± 12 kg, RFD 14000 ± 1300; S2 height 1.68 ± 0.05 m, body mass 56 ± 3 kg, HR 172 ± 7, 1RM 130 ± 12, Sport_Result 5730 ± 150 s.

- **Distribution and ranges:** every column is a normal distribution with a round mean and SD. S1 and S2 use different parameters for the same variable (S1 body mass 57 ± 5, S2 56 ± 3; S1 RFD 14000 ± 1300, S2 2700 ± 300).
- **Stream positions:** one seed (42), 5,160 consecutive draws. Each sheet takes 630 (S1) or 660 (S2) draws, column after column; S2 continues where S1's 2024 sheet ends (position 2520).
- **Independent columns:** each column is its own set of draws; the derived-looking columns (BMI, FFM, Fat (%), RER, VO2/HR) are not computed from the others (`checks.py` §7–8).
- **Precision:** the rounded generated value equals the published value in all 5,160 cells. The screen's own fit claimed 5,152 of them; the other 8 (S1 2021 E22, S1 2022 M9, S1 2023 E26:E31) reproduce too.
- The paper does not say the values were simulated.

Run `python replay.py`; it prints, last line:

```
5160 of 5160 published values reproduced (generated value rounded to the printed precision equals the published value).
```

## Published vs generated values

All 5,160 cells are in `compare.csv` (`published`, exact `generated`, `diff`). First three and last two athletes, S1 sheet 2021 (generated values rounded to 2 decimals):

<table>
<tr><th rowspan="2">Athlete</th><th colspan="2">BH (cm)</th><th colspan="2">BM (kg)</th><th colspan="2">HR (bpm)</th><th colspan="2">1RM (kg)</th><th colspan="2">RFD</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>Athlete_1</td><td>168.99</td><td>168.99</td><td>53.99</td><td>53.99</td><td>173.93</td><td>173.93</td><td>140.03</td><td>140.03</td><td>14984.09</td><td>14984.09</td></tr>
<tr><td>Athlete_2</td><td>166.45</td><td>166.45</td><td>66.26</td><td>66.26</td><td>168.62</td><td>168.62</td><td>116.44</td><td>116.44</td><td>12801.19</td><td>12801.19</td></tr>
<tr><td>Athlete_3</td><td>169.59</td><td>169.59</td><td>56.93</td><td>56.93</td><td>174.45</td><td>174.45</td><td>136.36</td><td>136.36</td><td>15130.49</td><td>15130.49</td></tr>
<tr><td>Athlete_29</td><td>164.6</td><td>164.60</td><td>58.66</td><td>58.66</td><td>175.94</td><td>175.94</td><td>107.55</td><td>107.55</td><td>14072.44</td><td>14072.44</td></tr>
<tr><td>Athlete_30</td><td>165.83</td><td>165.83</td><td>61.88</td><td>61.88</td><td>169.04</td><td>169.04</td><td>125.78</td><td>125.78</td><td>15422.45</td><td>15422.45</td></tr>
</table>

S2 sheet 2024 (generated values rounded to 3 decimals):

<table>
<tr><th rowspan="2">Athlete</th><th colspan="2">BH</th><th colspan="2">BM</th><th colspan="2">HR</th><th colspan="2">1RM</th><th colspan="2">Sport_Result</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>A01</td><td>1.632</td><td>1.632</td><td>56.504</td><td>56.504</td><td>178.081</td><td>178.081</td><td>135.989</td><td>135.989</td><td>5795.401</td><td>5795.401</td></tr>
<tr><td>A02</td><td>1.612</td><td>1.612</td><td>58.836</td><td>58.836</td><td>163.696</td><td>163.696</td><td>109.693</td><td>109.693</td><td>5856.576</td><td>5856.576</td></tr>
<tr><td>A03</td><td>1.601</td><td>1.601</td><td>57.502</td><td>57.502</td><td>176.115</td><td>176.115</td><td>127.955</td><td>127.955</td><td>5788.895</td><td>5788.895</td></tr>
<tr><td>A29</td><td>1.677</td><td>1.677</td><td>54.387</td><td>54.387</td><td>172.915</td><td>172.915</td><td>129.753</td><td>129.753</td><td>5702.378</td><td>5702.378</td></tr>
<tr><td>A30</td><td>1.652</td><td>1.652</td><td>57.966</td><td>57.966</td><td>171.009</td><td>171.009</td><td>133.47</td><td>133.470</td><td>5560.473</td><td>5560.473</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Transcription:** the CSV equals all 5,160 cells of the two spreadsheets (when they are in `sources/`).
2. **Table 1 p-values:** the paper lists 13 variables, all with a significant Kruskal–Wallis change over time (p = 0.0002–0.0021). The same test on the four yearly sheets (30 athletes each) gives p < 0.05 for 1 of 12 variables in S1 (Step Length, p = 0.004; the paper has 0.0004) and 0 of 13 in S2. Examples: Fat (%) paper 0.0002, S1 0.694, S2 0.309; Sport Result paper 0.0007, S2 0.103.
3. **Variability in the Results text:** "SD = 85.03 W" for MM in 2022 and 2024; the sheets give 55.8 and 62.3 W (S1) and 55.4 and 54.3 W (S2). "V = 23.32%" for lactate in 2021 (taken as SD/mean): S1 17.99%, S2 24.23%. "V ≈ 30.79%" for fat mass 2022–2024: S1 17.3–20.6%, S2 16.5–20.8%.
4. **R0 and regression:** the paper reports R0 > 0.70 (lactate, VO2max, HR, 1RM) and R0 = 0.69 for MM (Watt). In S2 (120 rows) the correlations with `Sport_Result` are −0.08, +0.04, −0.02, −0.09 and −0.08; the largest of 21 is |r| = 0.19. A linear regression of `Sport_Result` on HR, VE and Step_Length has R² = 0.001 (the paper: 0.61).
5. **The two spreadsheets disagree:** pairing Athlete_k with A0k in the same year, body mass correlates +0.07, HR +0.07, VO2max −0.06 and height −0.13 across the files. Means also differ: Cw 0.953 vs 0.238, MM power 635.9 vs 472 W, RFD 14,080 vs 2,671, step length 1.082 vs 1.301 m.
6. **Height across seasons:** mean within-athlete SD 3.63 cm (S1) and 4.48 cm (S2, converted) against an overall SD of 3.96 and 4.97 cm; the largest change in one athlete is 20.1 cm (S1) and 21.7 cm (S2). Between-athlete differences are not significant (ANOVA p = 0.38 and 0.27).
7. **Definitions:** BMI = BM/height² holds within 0.1 in 5 of 120 rows in each file; BM = FFM + BF within 1 kg in 12 (S1) and 15 (S2) rows; Fat (%) = 100·BF/BM within 1 point in 12 (S1) rows; RER = VCO2/VO2 within 0.02 in 11 rows of each file; VO2/HR in 16 rows (S1).
8. **Correlations:** the largest correlation between any two columns is 0.22 (S1) and 0.24 (S2); no pair exceeds the paper's 0.80 collinearity threshold. r(BM, BMI) is +0.15 and −0.00; r(VO2, VCO2) +0.11 and +0.08.
9. **Table 4:** "Actual (2024)" 01:35:32 equals 5,732 s. The S2 `Sport_Result` mean is 5,732.44 s (01:35:32) for 2023 and 5,755.41 s (01:35:55) for 2024. This may be chance.
10. **R is not the generator:** the paper's analyses use R, but `set.seed(42); 167 + 4*rnorm(3)` gives 172.48, 164.74, 168.45, not the published 168.99, 166.45, 169.59, which NumPy's generator gives.

## Not explained

- How or why the values entered the spreadsheets; the match does not say.
- The statistics of items 2–4 are not reproduced by either spreadsheet. They may come from other data (the paper points to OSF and Zenodo copies) or other processing; not tested.
- S1 has no `Sport_Result` column, so Table 4 and the Sport Result statistics can only be compared with S2.
- Stream positions beyond 5,159 were not tested against Tables 4–5.
- The g-Fisher p-values of Table 1 were not recomputed: the paper does not say which series the test used.

## Open checks

- The OSF (10.17605/OSF.IO/JRBK7, 10.17605/OSF.IO/KBGTH) and Zenodo (10.5281/zenodo.15170014, and 10.5281/zenodo.15180067 in the Data Availability text) copies of the data and the code (Supplemental Information 3 and the codebook, Supplemental Information 4) were not downloaded; whether they hold the same numbers, or raw measurements, is unchecked.
- Whether the athletes in S1 and S2 are paired by position (Athlete_k ↔ A0k) is assumed in item 5.
- No earlier version (thesis, preprint, conference paper) was found or compared.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- Generator: `numpy.random.RandomState` (legacy MT19937 with the polar normal method, `numpy_legacy:normal:even` in the screen's naming). `np.random.seed(42)` followed by successive `np.random.normal(mean, sd, 30)` calls is the same stream as one long `standard_normal` draw, because 30 is even and the polar method's cached second value never carries across calls.
- The screen fitted each of the 172 columns (21 × 4 + 22 × 4) as a separate reseeded block; `replay.py` is one program, with the columns in sheet order (S1 FFM, the fourth data column, is at positions 90–119 in 2021).
- No MATLAB/Octave or R replay is provided: the stream is NumPy's, and R's `rnorm` does not match (item 10).

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-14-21224-s001.xlsx [2021], column 'BH (cm)' | `np.random.seed(42)`, then `np.random.normal(167, 4, 30)` | — | 0–29 | 30 of 30 |
| F1B2 | peerj-14-21224-s001.xlsx [2021], column 'BM (kg)' | `np.random.seed(42)`, then `np.random.normal(57, 5, 60)` | — | 30–59 | 30 of 30 |
| F1B3 | peerj-14-21224-s001.xlsx [2021], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(20.5, 1.5, 90)` | — | 60–89 | 30 of 30 |
| F1B4 | peerj-14-21224-s001.xlsx [2021], column 'MM (kg)' | `np.random.seed(42)`, then `np.random.normal(23, 2.5, 150)` | — | 120–149 | 30 of 30 |
| F1B5 | peerj-14-21224-s001.xlsx [2021], column 'BF (kg)' | `np.random.seed(42)`, then `np.random.normal(13, 3, 180)` | — | 150–179 | 30 of 30 |
| F1B6 | peerj-14-21224-s001.xlsx [2021], column 'Fat (%)' | `np.random.seed(42)`, then `np.random.normal(18, 3, 210)` | — | 180–209 | 30 of 30 |
| F1B7 | peerj-14-21224-s001.xlsx [2021], column 'VO2max (ml/kg/min)' | `np.random.seed(42)`, then `np.random.normal(58, 4, 240)` | — | 210–239 | 30 of 30 |
| F1B8 | peerj-14-21224-s001.xlsx [2021], column 'VO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.2, 0.3, 270)` | — | 240–269 | 30 of 30 |
| F1B9 | peerj-14-21224-s001.xlsx [2021], column 'VCO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.3, 300)` | — | 270–299 | 30 of 30 |
| F1B10 | peerj-14-21224-s001.xlsx [2021], column 'V_E (l/min)' | `np.random.seed(42)`, then `np.random.normal(110, 10, 330)` | — | 300–329 | 30 of 30 |
| F1B11 | peerj-14-21224-s001.xlsx [2021], column 'HR (bpm)' | `np.random.seed(42)`, then `np.random.normal(174, 6, 360)` | — | 330–359 | 30 of 30 |
| F1B12 | peerj-14-21224-s001.xlsx [2021], column 'VO2/HR (ml)' | `np.random.seed(42)`, then `np.random.normal(18.2, 2, 390)` | — | 360–389 | 30 of 30 |
| F1B13 | peerj-14-21224-s001.xlsx [2021], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.96, 0.05, 420)` | — | 390–419 | 30 of 30 |
| F1B14 | peerj-14-21224-s001.xlsx [2021], column 'LT (LA mmol/l)' | `np.random.seed(42)`, then `np.random.normal(4, 0.6, 450)` | — | 420–449 | 30 of 30 |
| F1B15 | peerj-14-21224-s001.xlsx [2021], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.95, 0.08, 480)` | — | 450–479 | 30 of 30 |
| F1B16 | peerj-14-21224-s001.xlsx [2021], column 'Step Length (m)' | `np.random.seed(42)`, then `np.random.normal(1.08, 0.05, 510)` | — | 480–509 | 30 of 30 |
| F1B17 | peerj-14-21224-s001.xlsx [2021], column 'Speed (m/s)' | `np.random.seed(42)`, then `np.random.normal(3.3, 0.2, 540)` | — | 510–539 | 30 of 30 |
| F1B18 | peerj-14-21224-s001.xlsx [2021], column '1RM (kg)' | `np.random.seed(42)`, then `np.random.normal(130, 12, 570)` | — | 540–569 | 30 of 30 |
| F1B19 | peerj-14-21224-s001.xlsx [2021], column 'MM Power (Watt)' | `np.random.seed(42)`, then `np.random.normal(630, 60, 600)` | — | 570–599 | 30 of 30 |
| F1B20 | peerj-14-21224-s001.xlsx [2021], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(14000, 1300, 630)` | — | 600–629 | 30 of 30 |
| F1B21 | peerj-14-21224-s001.xlsx [2021], column 'FFM (kg)' | `np.random.seed(42)`, then `np.random.normal(44, 4, 120)` | — | 90–119 | 29 of 29 |
| F2B1 | peerj-14-21224-s001.xlsx [2022], column 'BH (cm)' | `np.random.seed(42)`, then `np.random.normal(167, 4, 660)` | — | 630–659 | 30 of 30 |
| F2B2 | peerj-14-21224-s001.xlsx [2022], column 'BM (kg)' | `np.random.seed(42)`, then `np.random.normal(57, 5, 690)` | — | 660–689 | 30 of 30 |
| F2B3 | peerj-14-21224-s001.xlsx [2022], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(20.5, 1.5, 720)` | — | 690–719 | 30 of 30 |
| F2B4 | peerj-14-21224-s001.xlsx [2022], column 'FFM (kg)' | `np.random.seed(42)`, then `np.random.normal(44, 4, 750)` | — | 720–749 | 30 of 30 |
| F2B5 | peerj-14-21224-s001.xlsx [2022], column 'MM (kg)' | `np.random.seed(42)`, then `np.random.normal(23, 2.5, 780)` | — | 750–779 | 30 of 30 |
| F2B6 | peerj-14-21224-s001.xlsx [2022], column 'BF (kg)' | `np.random.seed(42)`, then `np.random.normal(13, 3, 810)` | — | 780–809 | 30 of 30 |
| F2B7 | peerj-14-21224-s001.xlsx [2022], column 'Fat (%)' | `np.random.seed(42)`, then `np.random.normal(18, 3, 840)` | — | 810–839 | 30 of 30 |
| F2B8 | peerj-14-21224-s001.xlsx [2022], column 'VO2max (ml/kg/min)' | `np.random.seed(42)`, then `np.random.normal(58, 4, 870)` | — | 840–869 | 30 of 30 |
| F2B9 | peerj-14-21224-s001.xlsx [2022], column 'VO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.2, 0.3, 900)` | — | 870–899 | 30 of 30 |
| F2B10 | peerj-14-21224-s001.xlsx [2022], column 'VCO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.3, 930)` | — | 900–929 | 30 of 30 |
| F2B11 | peerj-14-21224-s001.xlsx [2022], column 'V_E (l/min)' | `np.random.seed(42)`, then `np.random.normal(110, 10, 960)` | — | 930–959 | 30 of 30 |
| F2B12 | peerj-14-21224-s001.xlsx [2022], column 'VO2/HR (ml)' | `np.random.seed(42)`, then `np.random.normal(18.2, 2, 1020)` | — | 990–1019 | 30 of 30 |
| F2B13 | peerj-14-21224-s001.xlsx [2022], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.96, 0.05, 1050)` | — | 1020–1049 | 30 of 30 |
| F2B14 | peerj-14-21224-s001.xlsx [2022], column 'LT (LA mmol/l)' | `np.random.seed(42)`, then `np.random.normal(4, 0.6, 1080)` | — | 1050–1079 | 30 of 30 |
| F2B15 | peerj-14-21224-s001.xlsx [2022], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.95, 0.08, 1110)` | — | 1080–1109 | 30 of 30 |
| F2B16 | peerj-14-21224-s001.xlsx [2022], column 'Step Length (m)' | `np.random.seed(42)`, then `np.random.normal(1.08, 0.05, 1140)` | — | 1110–1139 | 30 of 30 |
| F2B17 | peerj-14-21224-s001.xlsx [2022], column 'Speed (m/s)' | `np.random.seed(42)`, then `np.random.normal(3.3, 0.2, 1170)` | — | 1140–1169 | 30 of 30 |
| F2B18 | peerj-14-21224-s001.xlsx [2022], column '1RM (kg)' | `np.random.seed(42)`, then `np.random.normal(130, 12, 1200)` | — | 1170–1199 | 30 of 30 |
| F2B19 | peerj-14-21224-s001.xlsx [2022], column 'MM Power (Watt)' | `np.random.seed(42)`, then `np.random.normal(630, 60, 1230)` | — | 1200–1229 | 30 of 30 |
| F2B20 | peerj-14-21224-s001.xlsx [2022], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(14000, 1300, 1260)` | — | 1230–1259 | 30 of 30 |
| F2B21 | peerj-14-21224-s001.xlsx [2022], column 'HR (bpm)' | `np.random.seed(42)`, then `np.random.normal(174, 6, 990)` | — | 960–989 | 29 of 29 |
| F3B1 | peerj-14-21224-s001.xlsx [2023], column 'BH (cm)' | `np.random.seed(42)`, then `np.random.normal(167, 4, 1290)` | — | 1260–1289 | 30 of 30 |
| F3B2 | peerj-14-21224-s001.xlsx [2023], column 'BM (kg)' | `np.random.seed(42)`, then `np.random.normal(57, 5, 1320)` | — | 1290–1319 | 30 of 30 |
| F3B3 | peerj-14-21224-s001.xlsx [2023], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(20.5, 1.5, 1350)` | — | 1320–1349 | 30 of 30 |
| F3B4 | peerj-14-21224-s001.xlsx [2023], column 'MM (kg)' | `np.random.seed(42)`, then `np.random.normal(23, 2.5, 1410)` | — | 1380–1409 | 30 of 30 |
| F3B5 | peerj-14-21224-s001.xlsx [2023], column 'BF (kg)' | `np.random.seed(42)`, then `np.random.normal(13, 3, 1440)` | — | 1410–1439 | 30 of 30 |
| F3B6 | peerj-14-21224-s001.xlsx [2023], column 'Fat (%)' | `np.random.seed(42)`, then `np.random.normal(18, 3, 1470)` | — | 1440–1469 | 30 of 30 |
| F3B7 | peerj-14-21224-s001.xlsx [2023], column 'VO2max (ml/kg/min)' | `np.random.seed(42)`, then `np.random.normal(58, 4, 1500)` | — | 1470–1499 | 30 of 30 |
| F3B8 | peerj-14-21224-s001.xlsx [2023], column 'VO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.2, 0.3, 1530)` | — | 1500–1529 | 30 of 30 |
| F3B9 | peerj-14-21224-s001.xlsx [2023], column 'VCO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.3, 1560)` | — | 1530–1559 | 30 of 30 |
| F3B10 | peerj-14-21224-s001.xlsx [2023], column 'V_E (l/min)' | `np.random.seed(42)`, then `np.random.normal(110, 10, 1590)` | — | 1560–1589 | 30 of 30 |
| F3B11 | peerj-14-21224-s001.xlsx [2023], column 'HR (bpm)' | `np.random.seed(42)`, then `np.random.normal(174, 6, 1620)` | — | 1590–1619 | 30 of 30 |
| F3B12 | peerj-14-21224-s001.xlsx [2023], column 'VO2/HR (ml)' | `np.random.seed(42)`, then `np.random.normal(18.2, 2, 1650)` | — | 1620–1649 | 30 of 30 |
| F3B13 | peerj-14-21224-s001.xlsx [2023], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.96, 0.05, 1680)` | — | 1650–1679 | 30 of 30 |
| F3B14 | peerj-14-21224-s001.xlsx [2023], column 'LT (LA mmol/l)' | `np.random.seed(42)`, then `np.random.normal(4, 0.6, 1710)` | — | 1680–1709 | 30 of 30 |
| F3B15 | peerj-14-21224-s001.xlsx [2023], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.95, 0.08, 1740)` | — | 1710–1739 | 30 of 30 |
| F3B16 | peerj-14-21224-s001.xlsx [2023], column 'Step Length (m)' | `np.random.seed(42)`, then `np.random.normal(1.08, 0.05, 1770)` | — | 1740–1769 | 30 of 30 |
| F3B17 | peerj-14-21224-s001.xlsx [2023], column 'Speed (m/s)' | `np.random.seed(42)`, then `np.random.normal(3.3, 0.2, 1800)` | — | 1770–1799 | 30 of 30 |
| F3B18 | peerj-14-21224-s001.xlsx [2023], column '1RM (kg)' | `np.random.seed(42)`, then `np.random.normal(130, 12, 1830)` | — | 1800–1829 | 30 of 30 |
| F3B19 | peerj-14-21224-s001.xlsx [2023], column 'MM Power (Watt)' | `np.random.seed(42)`, then `np.random.normal(630, 60, 1860)` | — | 1830–1859 | 30 of 30 |
| F3B20 | peerj-14-21224-s001.xlsx [2023], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(14000, 1300, 1890)` | — | 1860–1889 | 30 of 30 |
| F3B21 | peerj-14-21224-s001.xlsx [2023], column 'FFM (kg)' | `np.random.seed(42)`, then `np.random.normal(44, 4, 1374)` | — | 1350–1373 | 24 of 24 |
| F4B1 | peerj-14-21224-s001.xlsx [2024], column 'BH (cm)' | `np.random.seed(42)`, then `np.random.normal(167, 4, 1920)` | — | 1890–1919 | 30 of 30 |
| F4B2 | peerj-14-21224-s001.xlsx [2024], column 'BM (kg)' | `np.random.seed(42)`, then `np.random.normal(57, 5, 1950)` | — | 1920–1949 | 30 of 30 |
| F4B3 | peerj-14-21224-s001.xlsx [2024], column 'BMI (kg/m²)' | `np.random.seed(42)`, then `np.random.normal(20.5, 1.5, 1980)` | — | 1950–1979 | 30 of 30 |
| F4B4 | peerj-14-21224-s001.xlsx [2024], column 'FFM (kg)' | `np.random.seed(42)`, then `np.random.normal(44, 4, 2010)` | — | 1980–2009 | 30 of 30 |
| F4B5 | peerj-14-21224-s001.xlsx [2024], column 'MM (kg)' | `np.random.seed(42)`, then `np.random.normal(23, 2.5, 2040)` | — | 2010–2039 | 30 of 30 |
| F4B6 | peerj-14-21224-s001.xlsx [2024], column 'BF (kg)' | `np.random.seed(42)`, then `np.random.normal(13, 3, 2070)` | — | 2040–2069 | 30 of 30 |
| F4B7 | peerj-14-21224-s001.xlsx [2024], column 'Fat (%)' | `np.random.seed(42)`, then `np.random.normal(18, 3, 2100)` | — | 2070–2099 | 30 of 30 |
| F4B8 | peerj-14-21224-s001.xlsx [2024], column 'VO2max (ml/kg/min)' | `np.random.seed(42)`, then `np.random.normal(58, 4, 2130)` | — | 2100–2129 | 30 of 30 |
| F4B9 | peerj-14-21224-s001.xlsx [2024], column 'VO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.2, 0.3, 2160)` | — | 2130–2159 | 30 of 30 |
| F4B10 | peerj-14-21224-s001.xlsx [2024], column 'VCO2 (l/min)' | `np.random.seed(42)`, then `np.random.normal(3.1, 0.3, 2190)` | — | 2160–2189 | 30 of 30 |
| F4B11 | peerj-14-21224-s001.xlsx [2024], column 'V_E (l/min)' | `np.random.seed(42)`, then `np.random.normal(110, 10, 2220)` | — | 2190–2219 | 30 of 30 |
| F4B12 | peerj-14-21224-s001.xlsx [2024], column 'HR (bpm)' | `np.random.seed(42)`, then `np.random.normal(174, 6, 2250)` | — | 2220–2249 | 30 of 30 |
| F4B13 | peerj-14-21224-s001.xlsx [2024], column 'VO2/HR (ml)' | `np.random.seed(42)`, then `np.random.normal(18.2, 2, 2280)` | — | 2250–2279 | 30 of 30 |
| F4B14 | peerj-14-21224-s001.xlsx [2024], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.96, 0.05, 2310)` | — | 2280–2309 | 30 of 30 |
| F4B15 | peerj-14-21224-s001.xlsx [2024], column 'LT (LA mmol/l)' | `np.random.seed(42)`, then `np.random.normal(4, 0.6, 2340)` | — | 2310–2339 | 30 of 30 |
| F4B16 | peerj-14-21224-s001.xlsx [2024], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.95, 0.08, 2370)` | — | 2340–2369 | 30 of 30 |
| F4B17 | peerj-14-21224-s001.xlsx [2024], column 'Step Length (m)' | `np.random.seed(42)`, then `np.random.normal(1.08, 0.05, 2400)` | — | 2370–2399 | 30 of 30 |
| F4B18 | peerj-14-21224-s001.xlsx [2024], column 'Speed (m/s)' | `np.random.seed(42)`, then `np.random.normal(3.3, 0.2, 2430)` | — | 2400–2429 | 30 of 30 |
| F4B19 | peerj-14-21224-s001.xlsx [2024], column '1RM (kg)' | `np.random.seed(42)`, then `np.random.normal(130, 12, 2460)` | — | 2430–2459 | 30 of 30 |
| F4B20 | peerj-14-21224-s001.xlsx [2024], column 'MM Power (Watt)' | `np.random.seed(42)`, then `np.random.normal(630, 60, 2490)` | — | 2460–2489 | 30 of 30 |
| F4B21 | peerj-14-21224-s001.xlsx [2024], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(14000, 1300, 2520)` | — | 2490–2519 | 30 of 30 |
| F5B1 | peerj-14-21224-s002.xlsx [2021], column 'BH' | `np.random.seed(42)`, then `np.random.normal(1.68, 0.05, 2550)` | — | 2520–2549 | 30 of 30 |
| F5B2 | peerj-14-21224-s002.xlsx [2021], column 'BM' | `np.random.seed(42)`, then `np.random.normal(56, 3, 2580)` | — | 2550–2579 | 30 of 30 |
| F5B3 | peerj-14-21224-s002.xlsx [2021], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 2610)` | — | 2580–2609 | 30 of 30 |
| F5B4 | peerj-14-21224-s002.xlsx [2021], column 'FFM' | `np.random.seed(42)`, then `np.random.normal(44.5, 2.5, 2640)` | — | 2610–2639 | 30 of 30 |
| F5B5 | peerj-14-21224-s002.xlsx [2021], column 'MM_kg' | `np.random.seed(42)`, then `np.random.normal(25, 1.8, 2670)` | — | 2640–2669 | 30 of 30 |
| F5B6 | peerj-14-21224-s002.xlsx [2021], column 'BF' | `np.random.seed(42)`, then `np.random.normal(10.5, 2, 2700)` | — | 2670–2699 | 30 of 30 |
| F5B7 | peerj-14-21224-s002.xlsx [2021], column 'Fat_pct' | `np.random.seed(42)`, then `np.random.normal(18.5, 3, 2730)` | — | 2700–2729 | 30 of 30 |
| F5B8 | peerj-14-21224-s002.xlsx [2021], column 'VO2max' | `np.random.seed(42)`, then `np.random.normal(55, 4.5, 2760)` | — | 2730–2759 | 30 of 30 |
| F5B9 | peerj-14-21224-s002.xlsx [2021], column 'VO2' | `np.random.seed(42)`, then `np.random.normal(3, 0.3, 2790)` | — | 2760–2789 | 30 of 30 |
| F5B10 | peerj-14-21224-s002.xlsx [2021], column 'VCO2' | `np.random.seed(42)`, then `np.random.normal(2.8, 0.25, 2820)` | — | 2790–2819 | 30 of 30 |
| F5B11 | peerj-14-21224-s002.xlsx [2021], column 'VE' | `np.random.seed(42)`, then `np.random.normal(95, 10, 2850)` | — | 2820–2849 | 30 of 30 |
| F5B12 | peerj-14-21224-s002.xlsx [2021], column 'HR' | `np.random.seed(42)`, then `np.random.normal(172, 7, 2880)` | — | 2850–2879 | 30 of 30 |
| F5B13 | peerj-14-21224-s002.xlsx [2021], column 'VO2_HR' | `np.random.seed(42)`, then `np.random.normal(17.5, 1.5, 2910)` | — | 2880–2909 | 30 of 30 |
| F5B14 | peerj-14-21224-s002.xlsx [2021], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.92, 0.05, 2940)` | — | 2910–2939 | 30 of 30 |
| F5B15 | peerj-14-21224-s002.xlsx [2021], column 'LA' | `np.random.seed(42)`, then `np.random.normal(5.5, 1.2, 2970)` | — | 2940–2969 | 30 of 30 |
| F5B16 | peerj-14-21224-s002.xlsx [2021], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.24, 0.02, 3000)` | — | 2970–2999 | 30 of 30 |
| F5B17 | peerj-14-21224-s002.xlsx [2021], column 'Step_Length' | `np.random.seed(42)`, then `np.random.normal(1.3, 0.08, 3030)` | — | 3000–3029 | 30 of 30 |
| F5B18 | peerj-14-21224-s002.xlsx [2021], column 'Speed' | `np.random.seed(42)`, then `np.random.normal(3.35, 0.12, 3060)` | — | 3030–3059 | 30 of 30 |
| F5B19 | peerj-14-21224-s002.xlsx [2021], column '1RM' | `np.random.seed(42)`, then `np.random.normal(130, 12, 3090)` | — | 3060–3089 | 30 of 30 |
| F5B20 | peerj-14-21224-s002.xlsx [2021], column 'MM_Watt' | `np.random.seed(42)`, then `np.random.normal(480, 55, 3120)` | — | 3090–3119 | 30 of 30 |
| F5B21 | peerj-14-21224-s002.xlsx [2021], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(2700, 300, 3150)` | — | 3120–3149 | 30 of 30 |
| F5B22 | peerj-14-21224-s002.xlsx [2021], column 'Sport_Result' | `np.random.seed(42)`, then `np.random.normal(5730, 150, 3180)` | — | 3150–3179 | 30 of 30 |
| F6B1 | peerj-14-21224-s002.xlsx [2022], column 'BH' | `np.random.seed(42)`, then `np.random.normal(1.68, 0.05, 3210)` | — | 3180–3209 | 30 of 30 |
| F6B2 | peerj-14-21224-s002.xlsx [2022], column 'BM' | `np.random.seed(42)`, then `np.random.normal(56, 3, 3240)` | — | 3210–3239 | 30 of 30 |
| F6B3 | peerj-14-21224-s002.xlsx [2022], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 3270)` | — | 3240–3269 | 30 of 30 |
| F6B4 | peerj-14-21224-s002.xlsx [2022], column 'FFM' | `np.random.seed(42)`, then `np.random.normal(44.5, 2.5, 3300)` | — | 3270–3299 | 30 of 30 |
| F6B5 | peerj-14-21224-s002.xlsx [2022], column 'MM_kg' | `np.random.seed(42)`, then `np.random.normal(25, 1.8, 3330)` | — | 3300–3329 | 30 of 30 |
| F6B6 | peerj-14-21224-s002.xlsx [2022], column 'BF' | `np.random.seed(42)`, then `np.random.normal(10.5, 2, 3360)` | — | 3330–3359 | 30 of 30 |
| F6B7 | peerj-14-21224-s002.xlsx [2022], column 'Fat_pct' | `np.random.seed(42)`, then `np.random.normal(18.5, 3, 3390)` | — | 3360–3389 | 30 of 30 |
| F6B8 | peerj-14-21224-s002.xlsx [2022], column 'VO2max' | `np.random.seed(42)`, then `np.random.normal(55, 4.5, 3420)` | — | 3390–3419 | 30 of 30 |
| F6B9 | peerj-14-21224-s002.xlsx [2022], column 'VO2' | `np.random.seed(42)`, then `np.random.normal(3, 0.3, 3450)` | — | 3420–3449 | 30 of 30 |
| F6B10 | peerj-14-21224-s002.xlsx [2022], column 'VCO2' | `np.random.seed(42)`, then `np.random.normal(2.8, 0.25, 3480)` | — | 3450–3479 | 30 of 30 |
| F6B11 | peerj-14-21224-s002.xlsx [2022], column 'VE' | `np.random.seed(42)`, then `np.random.normal(95, 10, 3510)` | — | 3480–3509 | 30 of 30 |
| F6B12 | peerj-14-21224-s002.xlsx [2022], column 'HR' | `np.random.seed(42)`, then `np.random.normal(172, 7, 3540)` | — | 3510–3539 | 30 of 30 |
| F6B13 | peerj-14-21224-s002.xlsx [2022], column 'VO2_HR' | `np.random.seed(42)`, then `np.random.normal(17.5, 1.5, 3570)` | — | 3540–3569 | 30 of 30 |
| F6B14 | peerj-14-21224-s002.xlsx [2022], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.92, 0.05, 3600)` | — | 3570–3599 | 30 of 30 |
| F6B15 | peerj-14-21224-s002.xlsx [2022], column 'LA' | `np.random.seed(42)`, then `np.random.normal(5.5, 1.2, 3630)` | — | 3600–3629 | 30 of 30 |
| F6B16 | peerj-14-21224-s002.xlsx [2022], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.24, 0.02, 3660)` | — | 3630–3659 | 30 of 30 |
| F6B17 | peerj-14-21224-s002.xlsx [2022], column 'Step_Length' | `np.random.seed(42)`, then `np.random.normal(1.3, 0.08, 3690)` | — | 3660–3689 | 30 of 30 |
| F6B18 | peerj-14-21224-s002.xlsx [2022], column 'Speed' | `np.random.seed(42)`, then `np.random.normal(3.35, 0.12, 3720)` | — | 3690–3719 | 30 of 30 |
| F6B19 | peerj-14-21224-s002.xlsx [2022], column '1RM' | `np.random.seed(42)`, then `np.random.normal(130, 12, 3750)` | — | 3720–3749 | 30 of 30 |
| F6B20 | peerj-14-21224-s002.xlsx [2022], column 'MM_Watt' | `np.random.seed(42)`, then `np.random.normal(480, 55, 3780)` | — | 3750–3779 | 30 of 30 |
| F6B21 | peerj-14-21224-s002.xlsx [2022], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(2700, 300, 3810)` | — | 3780–3809 | 30 of 30 |
| F6B22 | peerj-14-21224-s002.xlsx [2022], column 'Sport_Result' | `np.random.seed(42)`, then `np.random.normal(5730, 150, 3840)` | — | 3810–3839 | 30 of 30 |
| F7B1 | peerj-14-21224-s002.xlsx [2023], column 'BH' | `np.random.seed(42)`, then `np.random.normal(1.68, 0.05, 3870)` | — | 3840–3869 | 30 of 30 |
| F7B2 | peerj-14-21224-s002.xlsx [2023], column 'BM' | `np.random.seed(42)`, then `np.random.normal(56, 3, 3900)` | — | 3870–3899 | 30 of 30 |
| F7B3 | peerj-14-21224-s002.xlsx [2023], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 3930)` | — | 3900–3929 | 30 of 30 |
| F7B4 | peerj-14-21224-s002.xlsx [2023], column 'FFM' | `np.random.seed(42)`, then `np.random.normal(44.5, 2.5, 3960)` | — | 3930–3959 | 30 of 30 |
| F7B5 | peerj-14-21224-s002.xlsx [2023], column 'MM_kg' | `np.random.seed(42)`, then `np.random.normal(25, 1.8, 3990)` | — | 3960–3989 | 30 of 30 |
| F7B6 | peerj-14-21224-s002.xlsx [2023], column 'BF' | `np.random.seed(42)`, then `np.random.normal(10.5, 2, 4020)` | — | 3990–4019 | 30 of 30 |
| F7B7 | peerj-14-21224-s002.xlsx [2023], column 'Fat_pct' | `np.random.seed(42)`, then `np.random.normal(18.5, 3, 4050)` | — | 4020–4049 | 30 of 30 |
| F7B8 | peerj-14-21224-s002.xlsx [2023], column 'VO2max' | `np.random.seed(42)`, then `np.random.normal(55, 4.5, 4080)` | — | 4050–4079 | 30 of 30 |
| F7B9 | peerj-14-21224-s002.xlsx [2023], column 'VO2' | `np.random.seed(42)`, then `np.random.normal(3, 0.3, 4110)` | — | 4080–4109 | 30 of 30 |
| F7B10 | peerj-14-21224-s002.xlsx [2023], column 'VCO2' | `np.random.seed(42)`, then `np.random.normal(2.8, 0.25, 4140)` | — | 4110–4139 | 30 of 30 |
| F7B11 | peerj-14-21224-s002.xlsx [2023], column 'VE' | `np.random.seed(42)`, then `np.random.normal(95, 10, 4170)` | — | 4140–4169 | 30 of 30 |
| F7B12 | peerj-14-21224-s002.xlsx [2023], column 'HR' | `np.random.seed(42)`, then `np.random.normal(172, 7, 4200)` | — | 4170–4199 | 30 of 30 |
| F7B13 | peerj-14-21224-s002.xlsx [2023], column 'VO2_HR' | `np.random.seed(42)`, then `np.random.normal(17.5, 1.5, 4230)` | — | 4200–4229 | 30 of 30 |
| F7B14 | peerj-14-21224-s002.xlsx [2023], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.92, 0.05, 4260)` | — | 4230–4259 | 30 of 30 |
| F7B15 | peerj-14-21224-s002.xlsx [2023], column 'LA' | `np.random.seed(42)`, then `np.random.normal(5.5, 1.2, 4290)` | — | 4260–4289 | 30 of 30 |
| F7B16 | peerj-14-21224-s002.xlsx [2023], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.24, 0.02, 4320)` | — | 4290–4319 | 30 of 30 |
| F7B17 | peerj-14-21224-s002.xlsx [2023], column 'Step_Length' | `np.random.seed(42)`, then `np.random.normal(1.3, 0.08, 4350)` | — | 4320–4349 | 30 of 30 |
| F7B18 | peerj-14-21224-s002.xlsx [2023], column 'Speed' | `np.random.seed(42)`, then `np.random.normal(3.35, 0.12, 4380)` | — | 4350–4379 | 30 of 30 |
| F7B19 | peerj-14-21224-s002.xlsx [2023], column '1RM' | `np.random.seed(42)`, then `np.random.normal(130, 12, 4410)` | — | 4380–4409 | 30 of 30 |
| F7B20 | peerj-14-21224-s002.xlsx [2023], column 'MM_Watt' | `np.random.seed(42)`, then `np.random.normal(480, 55, 4440)` | — | 4410–4439 | 30 of 30 |
| F7B21 | peerj-14-21224-s002.xlsx [2023], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(2700, 300, 4470)` | — | 4440–4469 | 30 of 30 |
| F7B22 | peerj-14-21224-s002.xlsx [2023], column 'Sport_Result' | `np.random.seed(42)`, then `np.random.normal(5730, 150, 4500)` | — | 4470–4499 | 30 of 30 |
| F8B1 | peerj-14-21224-s002.xlsx [2024], column 'BH' | `np.random.seed(42)`, then `np.random.normal(1.68, 0.05, 4530)` | — | 4500–4529 | 30 of 30 |
| F8B2 | peerj-14-21224-s002.xlsx [2024], column 'BM' | `np.random.seed(42)`, then `np.random.normal(56, 3, 4560)` | — | 4530–4559 | 30 of 30 |
| F8B3 | peerj-14-21224-s002.xlsx [2024], column 'BMI' | `np.random.seed(42)`, then `np.random.normal(19.8, 1.2, 4590)` | — | 4560–4589 | 30 of 30 |
| F8B4 | peerj-14-21224-s002.xlsx [2024], column 'FFM' | `np.random.seed(42)`, then `np.random.normal(44.5, 2.5, 4620)` | — | 4590–4619 | 30 of 30 |
| F8B5 | peerj-14-21224-s002.xlsx [2024], column 'MM_kg' | `np.random.seed(42)`, then `np.random.normal(25, 1.8, 4650)` | — | 4620–4649 | 30 of 30 |
| F8B6 | peerj-14-21224-s002.xlsx [2024], column 'BF' | `np.random.seed(42)`, then `np.random.normal(10.5, 2, 4680)` | — | 4650–4679 | 30 of 30 |
| F8B7 | peerj-14-21224-s002.xlsx [2024], column 'Fat_pct' | `np.random.seed(42)`, then `np.random.normal(18.5, 3, 4710)` | — | 4680–4709 | 30 of 30 |
| F8B8 | peerj-14-21224-s002.xlsx [2024], column 'VO2max' | `np.random.seed(42)`, then `np.random.normal(55, 4.5, 4740)` | — | 4710–4739 | 30 of 30 |
| F8B9 | peerj-14-21224-s002.xlsx [2024], column 'VO2' | `np.random.seed(42)`, then `np.random.normal(3, 0.3, 4770)` | — | 4740–4769 | 30 of 30 |
| F8B10 | peerj-14-21224-s002.xlsx [2024], column 'VCO2' | `np.random.seed(42)`, then `np.random.normal(2.8, 0.25, 4800)` | — | 4770–4799 | 30 of 30 |
| F8B11 | peerj-14-21224-s002.xlsx [2024], column 'VE' | `np.random.seed(42)`, then `np.random.normal(95, 10, 4830)` | — | 4800–4829 | 30 of 30 |
| F8B12 | peerj-14-21224-s002.xlsx [2024], column 'HR' | `np.random.seed(42)`, then `np.random.normal(172, 7, 4860)` | — | 4830–4859 | 30 of 30 |
| F8B13 | peerj-14-21224-s002.xlsx [2024], column 'VO2_HR' | `np.random.seed(42)`, then `np.random.normal(17.5, 1.5, 4890)` | — | 4860–4889 | 30 of 30 |
| F8B14 | peerj-14-21224-s002.xlsx [2024], column 'RER' | `np.random.seed(42)`, then `np.random.normal(0.92, 0.05, 4920)` | — | 4890–4919 | 30 of 30 |
| F8B15 | peerj-14-21224-s002.xlsx [2024], column 'LA' | `np.random.seed(42)`, then `np.random.normal(5.5, 1.2, 4950)` | — | 4920–4949 | 30 of 30 |
| F8B16 | peerj-14-21224-s002.xlsx [2024], column 'Cw' | `np.random.seed(42)`, then `np.random.normal(0.24, 0.02, 4980)` | — | 4950–4979 | 30 of 30 |
| F8B17 | peerj-14-21224-s002.xlsx [2024], column 'Step_Length' | `np.random.seed(42)`, then `np.random.normal(1.3, 0.08, 5010)` | — | 4980–5009 | 30 of 30 |
| F8B18 | peerj-14-21224-s002.xlsx [2024], column 'Speed' | `np.random.seed(42)`, then `np.random.normal(3.35, 0.12, 5040)` | — | 5010–5039 | 30 of 30 |
| F8B19 | peerj-14-21224-s002.xlsx [2024], column '1RM' | `np.random.seed(42)`, then `np.random.normal(130, 12, 5070)` | — | 5040–5069 | 30 of 30 |
| F8B20 | peerj-14-21224-s002.xlsx [2024], column 'MM_Watt' | `np.random.seed(42)`, then `np.random.normal(480, 55, 5100)` | — | 5070–5099 | 30 of 30 |
| F8B21 | peerj-14-21224-s002.xlsx [2024], column 'RFD' | `np.random.seed(42)`, then `np.random.normal(2700, 300, 5130)` | — | 5100–5129 | 30 of 30 |
| F8B22 | peerj-14-21224-s002.xlsx [2024], column 'Sport_Result' | `np.random.seed(42)`, then `np.random.normal(5730, 150, 5160)` | — | 5130–5159 | 30 of 30 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `PeerJ-2026-PMC13200623-10.7717--peerj.21224-race-walking-training-dataset.csv` | the published values (long format: file, sheet, cell, athlete, column, published) |
| `replay.py` | regenerates every value with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, exact generated value and difference for each of the 5,160 cells |
| `checks.py` | consistency checks that need no generator (items above) |
| `requirements.txt` | `numpy`, `scipy`, `openpyxl` (the last only for the optional transcription check) |
| `sources/` | the two supplementary spreadsheets (not committed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The authors received no funding for this work."
