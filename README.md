# Reproducing data in "Impact of GNRI-defined nutritional status on postoperative prognosis after hip arthroplasty for femoral neck fracture in older adults" with a random number generator

**Summary**

- In the per-patient sheet of Supplementary Table 1 (900 patients), **all 17,100 cells of 19 columns** are reproduced exactly by NumPy's legacy generator `RandomState(42)`. These are the 12 baseline columns (age, sex, BMI, GNRI, albumin, hemoglobin, ASA class, Charlson index, diabetes, CKD, cognitive impairment, preoperative wait) and the 7 perioperative columns (THA, cemented implant, operative time, blood loss, transfusion, ICU admission, time to mobilization).
- The recipe is `normal(mean, sd, n)` rounded to the printed decimals for the continuous columns and `binomial(1, p, n)` for the yes/no columns, drawn group by group (NNF, MNF, SNF). The generator is seeded with 42 for the baseline columns and seeded with 42 again for the perioperative columns.
- The paper presents the sheet as the records of a "single-center retrospective observational study" of patients treated in 2018–2023 and does not say that any values were simulated.
- The sheet is the data behind the article's tables: all 36 group means ± SDs in Tables 1, 2 and 7, all 29 rows of counts in Tables 1–5 and 7, and all 29 chi-square p-values equal the values recomputed from the sheet.
- GNRI and albumin were drawn independently of each other: in 302 of 900 rows the GNRI is higher than the formula in the Methods allows for that row's albumin.

**Paper.** Sun C., Liu Y., Wang Z. "Impact of GNRI-defined nutritional status on postoperative prognosis after hip arthroplasty for femoral neck fracture in older adults." *Frontiers in Nutrition* 2026; 13: 1945382, published 4 December 2026.
[doi:10.3389/fnut.2026.1945382](https://doi.org/10.3389/fnut.2026.1945382) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13881601).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article's supplementary material at
   <https://www.frontiersin.org/articles/10.3389/fnut.2026.1945382/full#supplementary-material>
   (also linked from the [Europe PMC page](https://europepmc.org/article/PMC/PMC13881601)) and
   download `Table_1.XLSX`. Its only sheet, `Sheet1`, has a header row and 900 patient rows: NNF in
   rows 2–399, MNF in rows 400–731 and SNF in rows 732–901. The reproduced cells are columns B–T
   (`Age` to `Mobilization_Days`), rows 2–901. `supplementary_table_1.csv` in this repository is a
   transcription of the whole sheet (all 42 columns), with the sheet row number added as
   `sheet_row`.
2. **Get the code.**

   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Nutrition-2026-PMC13881601-10.3389--fnut.2026.1945382-gnri-hip-arthroplasty-cohort.git
   cd Frontiers-in-Nutrition-2026-PMC13881601-10.3389--fnut.2026.1945382-gnri-hip-arthroplasty-cohort
   ```
3. **Install.** Python 3, then:

   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState`, whose stream has not changed between NumPy
   versions. `checks.py` also uses SciPy.
4. **Run the replay.**

   ```
   python replay.py
   ```
   It prints:

   ```
   Age                     900 of  900
   Female                  900 of  900
   BMI                     900 of  900
   GNRI                    900 of  900
   Albumin                 900 of  900
   Hemoglobin              900 of  900
   ASA_III_or_more         900 of  900
   CCI                     900 of  900
   Diabetes                900 of  900
   CKD_stage3plus          900 of  900
   Cognitive_impairment    900 of  900
   Preop_wait_gt48h        900 of  900
   THA                     900 of  900
   Cemented_Implant        900 of  900
   Operative_Time_min      900 of  900
   Blood_Loss_mL           900 of  900
   Mobilization_Days       900 of  900
   Transfusion             900 of  900
   ICU_Admission           900 of  900
   cells held at a lower bound (published = bound, draw below it): 42
   17100 of 17100 cells reproduced (19 columns x 900 patients, NumPy RandomState(42)).
   ```
   Success is the last line `17100 of 17100 cells reproduced` and exit status 0. The script also
   writes `compare.csv`, with the published value, the generated value and their difference for
   every one of the 17,100 cells.
5. **Check it by hand, without this repository's code.** Paste into a Python session:

   ```python
   import numpy as np
   rng = np.random.RandomState(42)
   age = rng.normal(75.2, 6.8, 398)        # NNF Age
   female = rng.binomial(1, 0.61, 398)     # NNF Female
   bmi = rng.normal(24.6, 4.1, 398)        # NNF BMI
   print(np.round(age[:4], 1))
   print(female[:4])
   print(np.round(bmi[:4], 1))
   ```
   It prints:

   ```
   [78.6 74.3 79.6 85.6]
   [0 0 0 1]
   [24.4 29.1 25.1 25.2]
   ```
   These equal `Sheet1` cells B2:B5 (`Age` 78.6, 74.3, 79.6, 85.6), C2:C5 (`Female` 0, 0, 0, 1)
   and D2:D5 (`BMI` 24.4, 29.1, 25.1, 25.2), the first four NNF patients.

## Dataset

Supplementary Table 1 is a single sheet with one row per patient: a `Group` column (NNF, MNF,
SNF) and 41 variables, from `Age` to `Vitamin_D_Deficiency`. Its columns are the variables of the
article's Tables 1–7, under programming-style names.

What the paper says the data are:

- Methods: "This retrospective observational study was carried out among older adults who
  underwent hip arthroplasty for femoral neck fractures at Department of Orthopaedics, Gongli
  Hospital of Shanghai Pudong New Area, Shanghai as a single-center retrospective observational
  study between January 1, 2018, and December 31, 2023, using routinely collected hospital
  records."
- Methods: "Serum albumin, hemoglobin, and creatinine were measured using routine preoperative
  laboratory assays."
- Methods: "Statistical analyses were performed on the 900-patient study cohort. SPSS 32.0 was
  used for analysis."
- Table 1 footnote: "Continuous variables are mean ± SD; categorical variables are events/total
  (%)."
- Data availability statement: "The original contributions presented in the study are included
  in the article/Supplementary material, further inquiries can be directed to the corresponding
  author."
- Ethics statement: "The participants provided their written informed consent to participate in
  this study."

The article contains no sentence about simulated, synthetic, random or example values (searched
for `simulat`, `random`, `synthetic`, `seed`, `hypothetical`, `illustrat`, `example`).

## Finding

This program regenerates every reproduced cell, in sheet order:

```python
import numpy as np

# Group sizes, in the order the rows appear in Supplementary Table 1
N_NNF, N_MNF, N_SNF = 398, 332, 170

# ---- Part 1: baseline columns (Table 1). One generator, seeded with 42. ----
rng = np.random.RandomState(42)

# NNF rows (sheet rows 2-399)
nnf = {}
nnf["Age"] = np.round(rng.normal(75.2, 6.8, N_NNF), 1)
nnf["Female"] = rng.binomial(1, 0.61, N_NNF)
nnf["BMI"] = np.round(rng.normal(24.6, 4.1, N_NNF), 1)
nnf["GNRI"] = np.round(rng.normal(96.9, 4.6, N_NNF), 1)
nnf["Albumin"] = np.round(rng.normal(3.86, 0.42, N_NNF), 2)
nnf["Hemoglobin"] = np.round(rng.normal(11.4, 1.6, N_NNF), 2)
nnf["ASA_III_or_more"] = rng.binomial(1, 0.61, N_NNF)
nnf["CCI"] = np.round(rng.normal(3.1, 1.4, N_NNF), 1)
nnf["Diabetes"] = rng.binomial(1, 0.21, N_NNF)
nnf["CKD_stage3plus"] = rng.binomial(1, 0.126, N_NNF)
nnf["Cognitive_impairment"] = rng.binomial(1, 0.173, N_NNF)
nnf["Preop_wait_gt48h"] = rng.binomial(1, 0.243, N_NNF)

# MNF rows (sheet rows 400-731)
mnf = {}
mnf["Age"] = np.round(rng.normal(77.1, 7.4, N_MNF), 1)
mnf["Female"] = rng.binomial(1, 0.566, N_MNF)
mnf["BMI"] = np.round(rng.normal(23.2, 3.8, N_MNF), 1)
mnf["GNRI"] = np.round(rng.normal(88.3, 3.7, N_MNF), 1)
mnf["Albumin"] = np.round(rng.normal(3.41, 0.51, N_MNF), 2)
mnf["Hemoglobin"] = np.round(rng.normal(10.8, 1.7, N_MNF), 2)
mnf["ASA_III_or_more"] = rng.binomial(1, 0.563, N_MNF)
mnf["CCI"] = np.round(rng.normal(3.8, 1.6, N_MNF), 1)
mnf["Diabetes"] = rng.binomial(1, 0.27, N_MNF)
mnf["CKD_stage3plus"] = rng.binomial(1, 0.189, N_MNF)
mnf["Cognitive_impairment"] = rng.binomial(1, 0.25, N_MNF)
mnf["Preop_wait_gt48h"] = rng.binomial(1, 0.34, N_MNF)

# SNF rows (sheet rows 732-901)
snf = {}
snf["Age"] = np.round(rng.normal(80.4, 8.1, N_SNF), 1)
snf["Female"] = rng.binomial(1, 0.72, N_SNF)
snf["BMI"] = np.round(rng.normal(21.5, 3.4, N_SNF), 1)
snf["GNRI"] = np.round(rng.normal(76.8, 4.2, N_SNF), 1)
snf["Albumin"] = np.round(rng.normal(2.88, 0.58, N_SNF), 2)
snf["Hemoglobin"] = np.round(rng.normal(10.1, 1.8, N_SNF), 2)
snf["ASA_III_or_more"] = rng.binomial(1, 0.72, N_SNF)
snf["CCI"] = np.round(rng.normal(4.6, 1.7, N_SNF), 1)
snf["Diabetes"] = rng.binomial(1, 0.32, N_SNF)
snf["CKD_stage3plus"] = rng.binomial(1, 0.25, N_SNF)
snf["Cognitive_impairment"] = rng.binomial(1, 0.38, N_SNF)
snf["Preop_wait_gt48h"] = rng.binomial(1, 0.47, N_SNF)

# ---- Part 2: perioperative columns (Table 2). The generator is seeded with 42 again. ----
rng = np.random.RandomState(42)

# NNF rows; operative time is held at 20 min or more, blood loss at 50 mL or more,
# time to mobilisation at 0.5 days or more
nnf["THA"] = rng.binomial(1, 0.461, N_NNF)
nnf["Cemented_Implant"] = rng.binomial(1, 0.612, N_NNF)
nnf["Operative_Time_min"] = np.round(np.clip(rng.normal(82, 21, N_NNF), 20, None), 1)
nnf["Blood_Loss_mL"] = np.round(np.clip(rng.normal(310, 120, N_NNF), 50, None)).astype(int)
nnf["Mobilization_Days"] = np.round(np.clip(rng.normal(2.3, 1.1, N_NNF), 0.5, None), 1)
nnf["Transfusion"] = rng.binomial(1, 0.18, N_NNF)
nnf["ICU_Admission"] = rng.binomial(1, 0.058, N_NNF)

# MNF rows
mnf["THA"] = rng.binomial(1, 0.44, N_MNF)
mnf["Cemented_Implant"] = rng.binomial(1, 0.645, N_MNF)
mnf["Operative_Time_min"] = np.round(np.clip(rng.normal(86, 24, N_MNF), 20, None), 1)
mnf["Blood_Loss_mL"] = np.round(np.clip(rng.normal(350, 140, N_MNF), 50, None)).astype(int)
mnf["Mobilization_Days"] = np.round(np.clip(rng.normal(3.1, 1.4, N_MNF), 0.5, None), 1)
mnf["Transfusion"] = rng.binomial(1, 0.27, N_MNF)
mnf["ICU_Admission"] = rng.binomial(1, 0.12, N_MNF)

# SNF rows
snf["THA"] = rng.binomial(1, 0.414, N_SNF)
snf["Cemented_Implant"] = rng.binomial(1, 0.68, N_SNF)
snf["Operative_Time_min"] = np.round(np.clip(rng.normal(91, 27, N_SNF), 20, None), 1)
snf["Blood_Loss_mL"] = np.round(np.clip(rng.normal(410, 160, N_SNF), 50, None)).astype(int)
snf["Mobilization_Days"] = np.round(np.clip(rng.normal(4.2, 1.8, N_SNF), 0.5, None), 1)
snf["Transfusion"] = rng.binomial(1, 0.40, N_SNF)
snf["ICU_Admission"] = rng.binomial(1, 0.21, N_SNF)
```

- **Continuous columns: 8,100 cells.** Age, BMI, GNRI, albumin, hemoglobin and the Charlson
  index (Table 1), and operative time, blood loss and time to mobilization (Table 2), are
  `normal(mean, sd, n)` with round constants for each group, rounded to the sheet's decimals
  (1 or 2; blood loss to whole mL).
- **Lower bounds.** Operative time is held at 20 min or more, blood loss at 50 mL or more and
  time to mobilization at 0.5 days or more. `replay.py` counts 42 cells whose draw is below the
  bound and whose published value is the bound itself.
- **Yes/no columns: 9,000 cells.** Sex, ASA ≥III, diabetes, CKD, cognitive impairment,
  preoperative wait >48 h (Table 1), and THA, cemented implant, transfusion and ICU admission
  (Table 2) are `binomial(1, p, n)`. Each such column fixes p only to an interval (for example
  NNF `Female` needs 0.6067 < p < 0.6106); the program uses the shortest decimal inside each
  interval, so the authors' own p may differ in later digits. What ties these columns to the
  generator is that each takes exactly one draw per patient and the next continuous column then
  reproduces at the very next stream position.
- **Order of the draws.** Within each part the program draws column by column in the sheet's
  column order, NNF first, then MNF, then SNF, without gaps. Part 1 (baseline, sheet columns B–M)
  starts from seed 42; part 2 (perioperative, columns N–T) starts from seed 42 again, with
  mobilization drawn after blood loss and before transfusion and ICU admission.
- **Not derived.** No column is computed from another. In particular GNRI is not computed from
  albumin and BMI (observation 5 below).
- The paper does not say that any of these values were simulated.

To run the program and compare it with the sheet, see "How to reproduce".

## Published vs generated values

The first two and last patient of each group, plus the first patient in each group with a value
held at a lower bound (rows 49, 487 and 739). Generated values are rounded as printed.

<table>
<tr><th rowspan=2>sheet row</th><th rowspan=2>Group</th><th colspan=2>Age</th><th colspan=2>Female</th><th colspan=2>BMI</th><th colspan=2>GNRI</th><th colspan=2>Albumin</th><th colspan=2>Hemoglobin</th><th colspan=2>CCI</th><th colspan=2>Operative_Time_min</th><th colspan=2>Blood_Loss_mL</th><th colspan=2>Mobilization_Days</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>2</td><td>NNF</td><td>78.6</td><td>78.6</td><td>0</td><td>0</td><td>24.4</td><td>24.4</td><td>100.9</td><td>100.9</td><td>3.38</td><td>3.38</td><td>9.49</td><td>9.49</td><td>1.9</td><td>1.9</td><td>84.3</td><td>84.3</td><td>518</td><td>518</td><td>2.8</td><td>2.8</td></tr>
<tr><td>3</td><td>NNF</td><td>74.3</td><td>74.3</td><td>0</td><td>0</td><td>29.1</td><td>29.1</td><td>99.2</td><td>99.2</td><td>3.78</td><td>3.78</td><td>11.63</td><td>11.63</td><td>2.2</td><td>2.2</td><td>97.2</td><td>97.2</td><td>334</td><td>334</td><td>4.7</td><td>4.7</td></tr>
<tr><td>49</td><td>NNF</td><td>82.4</td><td>82.4</td><td>1</td><td>1</td><td>25.1</td><td>25.1</td><td>95.4</td><td>95.4</td><td>3.52</td><td>3.52</td><td>13.60</td><td>13.60</td><td>4.0</td><td>4.0</td><td>70.6</td><td>70.6</td><td>50</td><td>50</td><td>3.0</td><td>3.0</td></tr>
<tr><td>399</td><td>NNF</td><td>84.4</td><td>84.4</td><td>1</td><td>1</td><td>25.5</td><td>25.5</td><td>103.7</td><td>103.7</td><td>3.39</td><td>3.39</td><td>16.38</td><td>16.38</td><td>2.8</td><td>2.8</td><td>67.5</td><td>67.5</td><td>377</td><td>377</td><td>3.3</td><td>3.3</td></tr>
<tr><td>400</td><td>MNF</td><td>86.0</td><td>86.0</td><td>1</td><td>1</td><td>24.1</td><td>24.1</td><td>94.9</td><td>94.9</td><td>3.32</td><td>3.32</td><td>8.29</td><td>8.29</td><td>4.9</td><td>4.9</td><td>83.1</td><td>83.1</td><td>507</td><td>507</td><td>3.7</td><td>3.7</td></tr>
<tr><td>401</td><td>MNF</td><td>65.8</td><td>65.8</td><td>1</td><td>1</td><td>25.6</td><td>25.6</td><td>88.3</td><td>88.3</td><td>3.74</td><td>3.74</td><td>13.64</td><td>13.64</td><td>0.6</td><td>0.6</td><td>88.2</td><td>88.2</td><td>675</td><td>675</td><td>3.9</td><td>3.9</td></tr>
<tr><td>431</td><td>MNF</td><td>84.8</td><td>84.8</td><td>1</td><td>1</td><td>28.1</td><td>28.1</td><td>86.3</td><td>86.3</td><td>3.61</td><td>3.61</td><td>9.28</td><td>9.28</td><td>5.2</td><td>5.2</td><td>20.0</td><td>20.0</td><td>331</td><td>331</td><td>2.5</td><td>2.5</td></tr>
<tr><td>731</td><td>MNF</td><td>86.4</td><td>86.4</td><td>1</td><td>1</td><td>18.6</td><td>18.6</td><td>89.8</td><td>89.8</td><td>2.64</td><td>2.64</td><td>8.01</td><td>8.01</td><td>1.5</td><td>1.5</td><td>62.4</td><td>62.4</td><td>290</td><td>290</td><td>5.4</td><td>5.4</td></tr>
<tr><td>732</td><td>SNF</td><td>85.1</td><td>85.1</td><td>0</td><td>0</td><td>23.8</td><td>23.8</td><td>74.4</td><td>74.4</td><td>3.47</td><td>3.47</td><td>9.91</td><td>9.91</td><td>5.1</td><td>5.1</td><td>108.4</td><td>108.4</td><td>423</td><td>423</td><td>4.1</td><td>4.1</td></tr>
<tr><td>733</td><td>SNF</td><td>78.2</td><td>78.2</td><td>1</td><td>1</td><td>24.7</td><td>24.7</td><td>74.3</td><td>74.3</td><td>2.62</td><td>2.62</td><td>7.98</td><td>7.98</td><td>6.6</td><td>6.6</td><td>91.5</td><td>91.5</td><td>293</td><td>293</td><td>1.7</td><td>1.7</td></tr>
<tr><td>739</td><td>SNF</td><td>76.0</td><td>76.0</td><td>1</td><td>1</td><td>24.9</td><td>24.9</td><td>78.3</td><td>78.3</td><td>3.29</td><td>3.29</td><td>11.29</td><td>11.29</td><td>2.9</td><td>2.9</td><td>20.0</td><td>20.0</td><td>480</td><td>480</td><td>5.7</td><td>5.7</td></tr>
<tr><td>901</td><td>SNF</td><td>78.1</td><td>78.1</td><td>0</td><td>0</td><td>18.5</td><td>18.5</td><td>77.7</td><td>77.7</td><td>2.07</td><td>2.07</td><td>8.57</td><td>8.57</td><td>3.7</td><td>3.7</td><td>85.4</td><td>85.4</td><td>816</td><td>816</td><td>5.4</td><td>5.4</td></tr>
</table>

`compare.csv` has all 17,100 cells. Its `generated` columns hold the generator's value before
rounding (after the lower bound, for the three bounded columns).

## Supporting observations (`python checks.py`)

1. **Group sizes.** The sheet has 398, 332 and 170 rows in NNF, MNF and SNF, as in the Methods.
2. **The article's tables are computed from this sheet.** All 36 group means and SDs of Tables 1,
   2 and 7 (including the three laboratory columns that are not reproduced) equal the sheet's own
   sample mean and SD to 2 decimals, and the one-way ANOVA p-values agree with the printed ones.
3. **Counts and chi-square tests.** All 29 rows of counts in Tables 1–5 and 7 equal the sheet's
   counts, and all 29 Pearson chi-square p-values recomputed from them equal the printed values.
4. **The tables print the sample statistics, not the generator's constants.** For example, NNF
   age is `normal(75.2, 6.8)` in the program and 75.34 ± 6.53 in Table 1; SNF blood loss is
   `normal(410, 160)` and 419.63 ± 164.33 in Table 2.
5. **GNRI does not follow from albumin.** The Methods state: "GNRI was calculated as 1.489 ×
   serum albumin (g/L) + 41.7 × (actual body weight/ideal body weight), with the weight ratio
   capped at 1.0." With albumin in g/dL, a row's GNRI can be at most 14.89 × albumin + 41.7. In
   302 of 900 rows (NNF 154, MNF 113, SNF 35) the sheet's GNRI is above that maximum, by up to
   22.0 points. Within groups, GNRI and albumin are uncorrelated (r = −0.025, 0.015, 0.051).
6. **Repeated minimum values.** Operative time = 20 appears 0, 2 and 1 times (NNF, MNF, SNF),
   blood loss = 50 appears 5, 6 and 0 times, and mobilization = 0.5 appears 19, 14 and 1 times.
   The unreproduced CRP and NLR columns also repeat their minimum, 0.1 (19 and 9 cells).
7. **The composite complication column does not match its components.** In 145 rows
   `Any_Complication` = 1 with none of SSI, pneumonia, delirium, DVT/PE, AKI or reoperation, and
   in 217 rows one of these is 1 while `Any_Complication` = 0. Table 3 labels the column "Any
   complication (recorded composite)".
8. **Mortality indicators are nested** (30 days ≤ 90 days ≤ 6 months ≤ 1 year) in every row.
9. **Table 4 footnote.** The sheet has 218 rows with two or more positive functional indicators
   and 226 with two or more positive discharge indicators, the numbers the footnote gives
   ("overlapping positive indicators were recorded in 218 and 226 patients").
10. **Searches for the columns that are not reproduced** (observations 10 and 11 of the output) are described under "Not explained".

## Figures

None of the article's four figures plots the reproduced columns: Figure 1 is a flowchart, Figures
2 and 4 are forest plots of odds ratios, and Figure 3 shows cumulative mortality, which is not
reproduced. There is therefore no figure comparison.

## Earlier versions and peer review

No preprint or earlier version by the same authors was found in Europe PMC. Frontiers publishes
the reviewers' names but not their reports, so there is no published review history to check.

## Not explained

- **The outcome columns** (`Any_Complication` to `Mortality_1y`, sheet columns U–AL, 18 columns)
  and `Vitamin_D_Deficiency` (column AP) are not reproduced. `checks.py` (observation 10) tests
  every window of the first 60,000 doubles of `RandomState(42)`, at two word alignments, for a
  single threshold that would make each column a `binomial(1, p)` or `rand() < p` block; there are
  no hits, while the positive controls (THA and Female) are found at their known positions. They
  may come from another seed, another generator, another way of drawing (for example a fixed
  number of events placed at random), or from records.
- **The laboratory columns** `CRP_mg_L`, `NLR` and `Serum_Creatinine_mg_dL` (columns AM–AO) are
  not reproduced. As normal draws at a fresh seed 42 or at the end of either part, at most 3% of
  cells fit (observation 11), and the `rngdetect` screen of all three columns per group against
  its index of generators and seeds found nothing (`screen/`).
- **Why two parts.** The perioperative columns restart from seed 42 rather than continuing the
  baseline stream; the program shows that they do, not why.

## Open checks

- Recompute the regression results (Tables 8, 9, 11, 12) from the sheet.
- Search other seeds and generators for the outcome and laboratory columns.

## Technical notes

- `normal()` in NumPy's legacy `RandomState` uses the polar method and caches the second value
  of each pair; `binomial(1, p)` takes one double per patient (for p ≤ 0.5 the result is 1 when
  the double exceeds 1 − p, for p > 0.5 when it does not exceed p). Because of this mix, the
  stream positions in the replay kit below (for example NNF BMI at 714–1111, NNF operative time
  at 616–1013) are positions in a stream of normal draws only; the 398 binomial draws for NNF
  `Female` take the place of about 316 normal draws. Part 1 and part 2 each restart at position 0.
- `replay.py` counts a cell as reproduced when the published value equals the generated value
  rounded to the sheet's decimals, after the lower bound where one applies.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-24).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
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
| F1B1 | Table_1.XLSX [Sheet1], column 'Ag | `np.random.seed(42)`, then `np.random.normal(75.2, 6.8, 398)` | — | 0–397 | 398 of 398 |
| F1B2 | Table_1.XLSX [Sheet1], column 'BM | `np.random.seed(42)`, then `np.random.normal(24.6, 4.1, 1112)` | — | 714–1111 | 398 of 398 |
| F1B3 | Table_1.XLSX [Sheet1], column 'GN | `np.random.seed(42)`, then `np.random.normal(96.9, 4.6, 1510)` | — | 1112–1509 | 398 of 398 |
| F1B4 | Table_1.XLSX [Sheet1], column 'Al | `np.random.seed(42)`, then `np.random.normal(3.86, 0.42, 1908)` | — | 1510–1907 | 398 of 398 |
| F1B5 | Table_1.XLSX [Sheet1], column 'He | `np.random.seed(42)`, then `np.random.normal(11.4, 1.6, 2306)` | — | 1908–2305 | 398 of 398 |
| F1B6 | Table_1.XLSX [Sheet1], column 'CC | `np.random.seed(42)`, then `np.random.normal(3.1, 1.4, 3040)` | — | 2642–3039 | 398 of 398 |
| F1B7 | Table_1.XLSX [Sheet1], column 'Op | `np.random.seed(42)`, then `np.random.normal(82, 21, 1014)` | — | 616–1013 | 398 of 398 |
| F1B8 | Table_1.XLSX [Sheet1], column 'Bl | `np.random.seed(42)`, then `np.random.normal(310, 120, 1412)` | — | 1014–1411 | 393 of 393 |
| F1B9 | Table_1.XLSX [Sheet1], column 'Mo | `np.random.seed(42)`, then `np.random.normal(2.3, 1.1, 1810)` | — | 1412–1809 | 383 of 383 |
| F1B10 | Table_1.XLSX [Sheet1], column 'Ag | `np.random.seed(42)`, then `np.random.normal(77.1, 7.4, 4626)` | — | 4294–4625 | 332 of 332 |
| F1B11 | Table_1.XLSX [Sheet1], column 'BM | `np.random.seed(42)`, then `np.random.normal(23.2, 3.8, 5220)` | — | 4888–5219 | 332 of 332 |
| F1B12 | Table_1.XLSX [Sheet1], column 'GN | `np.random.seed(42)`, then `np.random.normal(88.3, 3.7, 5552)` | — | 5220–5551 | 332 of 332 |
| F1B13 | Table_1.XLSX [Sheet1], column 'Al | `np.random.seed(42)`, then `np.random.normal(3.41, 0.51, 5884)` | — | 5552–5883 | 332 of 332 |
| F1B14 | Table_1.XLSX [Sheet1], column 'He | `np.random.seed(42)`, then `np.random.normal(10.8, 1.7, 6216)` | — | 5884–6215 | 332 of 332 |
| F1B15 | Table_1.XLSX [Sheet1], column 'Op | `np.random.seed(42)`, then `np.random.normal(86, 24, 3318)` | — | 2986–3317 | 330 of 330 |
| F1B16 | Table_1.XLSX [Sheet1], column 'Bl | `np.random.seed(42)`, then `np.random.normal(350, 140, 3650)` | — | 3318–3649 | 326 of 326 |
| F1B17 | Table_1.XLSX [Sheet1], column 'BM | `np.random.seed(42)`, then `np.random.normal(21.5, 3.4, 8358)` | — | 8188–8357 | 170 of 170 |
| F1B18 | Table_1.XLSX [Sheet1], column 'GN | `np.random.seed(42)`, then `np.random.normal(76.8, 4.2, 8528)` | — | 8358–8527 | 170 of 170 |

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
| `README.md` | this write-up |
| `supplementary_table_1.csv` | Supplementary Table 1 (`Table_1.XLSX`, `Sheet1`), all 900 rows and 42 columns, with `sheet_row` |
| `replay.py` | regenerates the 19 columns with NumPy and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and diff for each of the 17,100 cells |
| `checks.py` | table summaries and tests recomputed from the sheet, GNRI formula check, searches for the unreproduced columns |
| `readme_table.py` | prints the published-vs-generated table above from `compare.csv` |
| `screen/` | the `rngdetect` screen of the three laboratory columns per group (input CSV and result JSON) |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "The author(s) declared that financial support was received for this work and/or its publication. This work was supported by the Pudong New Area Health Commission Researcher-initiated clinical study project plan task: 2026-PWDL-34."
