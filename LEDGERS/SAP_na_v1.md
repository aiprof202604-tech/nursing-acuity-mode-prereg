# Statistical analysis plan (preregistration) — 261206NA v1

**Working title.** When the chart replaces the nurse: mandated switches from nurse-scored to claims-derived acuity assessment and threshold bunching in Japanese acute-care wards.

**Author.** Hiroyuki Tajima (ORCID 0000-0003-3817-4455). Prepared with AI assistance (Anthropic Claude); all decisions are the author's.

**Ethics.** Only public, ward- and hospital-level open data published by MHLW are used. No individual-level information is handled; the study falls outside the Japanese Ethical Guidelines for Life Science and Medical Research Involving Human Subjects (research using only widely available, non-personal existing information). No ethics review is required.

**Data status at commit time.** All open-data workbooks of the Bed Function Report (病床機能報告) for reporting years R2–R7 were downloaded. A header reader (`code/na_headers.py`) read only the first 8 rows of each sheet to identify column names. In ward sheets the header occupies about 5 rows, so up to 3 data rows per sheet were read by that program; for one ward (R5, Hokkaido file, first row) a handful of values were displayed while identifying columns (all of them 0 or "-"). No outcome was tabulated, plotted or summarised. Nothing else has been opened.

## 1. Policy facts (primary sources; MHLW PDFs, accessed 2026-12-06)

- Two methods exist for the general-ward acuity measure 重症度、医療・看護必要度: Ⅰ (A and C items scored by nurses on ward records, with some drug-related A items and C items coded from claims since 2020) and Ⅱ (A and C items derived from claims/procedure codes; B items scored by nurses in both). Source 001192170.pdf / 001575874.pdf.
- **Mandate 1 (M2020).** From the 2020 revision, hospitals with ≥400 licensed beds must use Ⅱ for 急性期一般入院料1–6 (and 特定機能病院7対1); wards in place on 2020-03-31 were deemed compliant until 2020-09-30 (001575874.pdf, p. "必要度Ⅱの要件化"). First compulsory month: **October 2020**.
- **Mandate 2 (M2022).** From the 2022 revision, Ⅱ is required for 急性期一般入院料1 in hospitals with ≥200 licensed beds and 入院料2–5 in hospitals with ≥400 beds, with a transition to 2022-12-31 (001161689.pdf; 001192170.pdf). First compulsory month: **January 2023**.
- Thresholds for the share of patients meeting the criteria differ by method, admission-fee level, bed size and revision; the full table (R2, R4, R6 revisions) is transcribed in `LEDGERS/thresholds.csv` from 001192170.pdf (R2 "現行" and R4 "改定後") and 001575874.pdf (R6), before any outcome is opened.

## 2. Data

MHLW Bed Function Report open data (manifest `LEDGERS/manifest.json`). Reporting year R(N) covers fiscal year N−1 (April–March), e.g. R5 = April 2022–March 2023. Ward sheet 様式1 contains, per ward and month, the assessment method (Ⅰ/Ⅱ) and the shares of patients meeting each criterion (A≥1, A≥2, A≥2&B≥3, A≥3, C≥1, and the composite "A≥2&B≥3 or A≥3 or C≥1"), plus the annual value; also licensed beds, the admission fee claimed, and staffing. Monthly items are optional fields.

Files used: R3 (FY2020) for M2020; R5 (FY2022) for M2022; R3–R7 for the bunching analysis.

## 3. Definitions (fixed now)

- Target wards: wards whose claimed fee (算定する入院基本料・特定入院料) is 急性期一般入院料1–6 (M2020) or 1–5 (M2022).
- Hospital licensed beds B: sum over the hospital's wards in the same file of general + long-term-care licensed beds (the open data report only these; psychiatric etc. are absent). Because B can undercount the regulatory count, assignment is treated as fuzzy and the observed method is the treatment.
- Mandated group: M2020 B ≥ 400; M2022 (入院料1 and B ≥ 200) or (入院料2–5 and B ≥ 400).
- Method series: monthly codes mapped to Ⅰ, Ⅱ or missing.
- Switcher: a ward whose non-missing monthly method changes once from Ⅰ to Ⅱ; switch month s = first Ⅱ month. **Forced switcher (FS):** switcher in the mandated group with s within two months before or at the first compulsory month. **Voluntary switcher (VS):** switcher not in the mandated group. **Stayers:** wards with the same method in every non-missing month (always-Ⅰ, always-Ⅱ).
- Share scale: if a column's maximum is ≤ 1 it is multiplied by 100; values outside [0, 100] are set missing and counted.
- Primary outcome Y: monthly composite share (pp).

## 4. Coverage rule (applied before outcomes are computed)

C-R: for each mandate, the monthly design is used only if ≥ 50 % of target wards have non-missing method and composite share in ≥ 10 of 12 months. Otherwise the pre-specified fallback F1 is used: hospitals linked by 医療機関コード（医科） between the years before and after the mandate, wards matched by name within hospital, outcome = annual composite share, same estimands with years in place of months.

## 5. Confirmatory hypotheses

Inference: cluster bootstrap over hospitals, 2,000 replicates, seed 261206, 99 % percentile intervals. "Supported" means the 99 % interval excludes 0 (or the stated bound).

- **H1 (mode effect, M2022 primary).** Event study on target wards: Y_wt = α_w + λ_t + Σ_k β_k·1[t − s_w = k]·FS_w + ε, with stayers and not-yet-switched wards as controls, k from −6 to +2, reference k = −1. Estimand Δ = mean(β_0, β_1, β_2). Expected sign: negative (claims-derived assessment yields lower shares). Two-sided test.
- **H2 (penalty larger than the allowance).** For 入院料1 FS wards in hospitals with B ≥ 200, the Ⅰ−Ⅱ threshold difference in the 2022 table is 3 pp (31 % vs 28 %). H2: Δ < −3 pp (one-sided at the 99 % bound), i.e. the mandated switch lowered reported acuity by more than the threshold allowance.
- **H3 (where the gap comes from).** Same model for the A-only criteria (A≥1, A≥2, A≥3), C≥1 and A≥2&B≥3. Prediction: the drop is concentrated in A-item criteria; reported with intervals, supported if the A≥2 drop's interval excludes 0 and C≥1's includes 0.
- **H4 (replication, M2020).** H1 repeated on R3 with first compulsory month October 2020. Supported if same sign as H1 and interval excludes 0.
- **H5 (threshold bunching).** For each reporting year R3–R7 and method, the ward's annual composite share minus its applicable threshold (`thresholds.csv`) is binned at 0.5 pp over [−10, +10]. Cells used: R2-period years (FY2020–21) fee levels 1, 5, 6 only (levels 2–4 carry bracketed transitional values whose scope is not stated in the source and are excluded); R4-period years (FY2022–23) levels 1–5 by bed band (B ≥ 200 / < 200); FY2024 levels 2–5 with the R6 values (level 1's R6 criteria, "A≥3 or C≥1" and "A≥2 or C≥1", are not reported as columns and are excluded). FY2024 annual values mix April–May (R4 rules) and June–March (R6 rules); FY2024 uses June–March monthly means when ≥ 8 of those 10 months are present, otherwise the ward is dropped for that year. A degree-5 polynomial fitted to bins outside [−1.5, +1.5] gives the counterfactual; bunching b = (observed − counterfactual count) in [0, +1.5) divided by the counterfactual count there. H5: pooled b > 0.
- **H6 (does data-driven assessment reduce bunching?).** b(Ⅰ) − b(Ⅱ) > 0.

## 6. Validity checks (pre-specified)

- V1 pre-trends: β_k for k = −6…−2; H1 is called causal only if the joint maximum |β_k| (pre) < 0.5·|Δ|.
- V2 placebo threshold: b computed at the other method's threshold (non-applicable) — expected ≈ 0.
- V3 placebo date: H1 with a false switch month six months earlier among stayers.
- V4 VS vs FS: Δ among voluntary switchers is reported; voluntary switchers were historically allowed to switch only when Ⅰ and Ⅱ agreed (gap ≤ 0.04 rule before 2020), so |Δ(VS)| < |Δ(FS)| is expected (exploratory).

## 7. Deviations

Any change is logged in `LEDGERS/DEVIATIONS_na.md` before the affected analysis runs.

## 8. Software

Python 3 (pandas, numpy, openpyxl). Downloads and parsing are resumable, parallel and print progress.
